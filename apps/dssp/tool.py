import csv
import gzip
import hashlib
import json
import os
import re
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen

import gemmi


MAX_BYTES = 50 * 1024 * 1024
CATEGORY_NAMES = {
    "_dssp_struct_summary.": "_dssp_residues.csv",
    "_dssp_struct_bridge_pairs.": "_dssp_bridge_pairs.csv",
    "_dssp_struct_ladder.": "_dssp_ladders.csv",
    "_dssp_statistics.": "_dssp_statistics.csv",
    "_dssp_statistics_hbond.": "_dssp_hbond_statistics.csv",
    "_dssp_statistics_histogram.": "_dssp_histograms.csv",
}


def load_coordinates(upload: Path | None, pdb_id: str) -> tuple[bytes, str, str]:
    identifier = pdb_id.strip().upper()
    if (upload is None) == (not identifier):
        raise ValueError("请在结构文件和 RCSB PDB 编号中选择一项。")
    if upload is None:
        if not re.fullmatch(r"[0-9][A-Z0-9]{3}", identifier):
            raise ValueError("请输入四位 PDB 编号，例如 1CRN。")
        with urlopen(f"https://files.rcsb.org/download/{identifier}.cif", timeout=30) as stream:
            coordinates = stream.read(MAX_BYTES + 1)
        return coordinates, f"{identifier}.cif", "cif"
    compressed = upload.suffix.lower() == ".gz"
    original = Path(upload.stem) if compressed else upload
    reader = gzip.open if compressed else open
    with reader(upload, "rb") as stream:
        coordinates = stream.read(MAX_BYTES + 1)
    return coordinates, upload.name, "pdb" if original.suffix.lower() in {".pdb", ".ent"} else "cif"


def clean_pdb(coordinates: bytes) -> tuple[bytes, list[int]]:
    kept = []
    removed = []
    after_cryst1 = False
    first_atom = False
    for index, line in enumerate(coordinates.splitlines(keepends=True), start=1):
        record = line[:6].strip()
        if record == b"CRYST1":
            after_cryst1 = True
        if record in {b"ATOM", b"HETATM"}:
            first_atom = True
        unwanted_remark = record == b"REMARK" and (
            not line[7:10].strip().isdigit() or (after_cryst1 and not first_atom)
        )
        if unwanted_remark or line.strip() == b"TER":
            removed.append(index)
        else:
            kept.append(line)
    return b"".join(kept), removed


def export_tables(coordinate_file: Path, output: Path) -> None:
    block = gemmi.cif.read_file(str(coordinate_file)).sole_block()
    for category in block.get_mmcif_category_names():
        if not category.startswith("_dssp_"):
            continue
        fields = block.get_mmcif_category(category)
        if not fields:
            continue
        filename = CATEGORY_NAMES.get(category, f"{category.rstrip('.')}.csv")
        with (output / filename).open("w", newline="", encoding="utf-8") as stream:
            writer = csv.writer(stream)
            writer.writerow(fields)
            writer.writerows(zip(*fields.values(), strict=True))


def native_environment(workspace: Path) -> dict[str, str] | None:
    parts = sorted(Path("/opt/dssp/components").glob("components.cif.gz.*"))
    if not parts:
        return None
    packed = workspace / "components.cif.gz"
    with packed.open("wb") as combined:
        for part in parts:
            with part.open("rb") as stream:
                shutil.copyfileobj(stream, combined)
    with gzip.open(packed, "rb") as compressed, (workspace / "components.cif").open("wb") as raw:
        shutil.copyfileobj(compressed, raw)
    packed.unlink()
    return {**os.environ, "LIBCIFPP_DATA_DIR": str(workspace)}


def annotate(options, upload: Path | None, dictionary: Path | None, output: Path) -> None:
    coordinates, source_name, kind = load_coordinates(upload, options.pdb_id)
    if not coordinates.strip() or len(coordinates) > MAX_BYTES:
        raise ValueError("结构文件不能为空，解压后上限为 50 MiB。")
    cleaned, removed = clean_pdb(coordinates) if kind == "pdb" else (coordinates, [])
    output.mkdir(parents=True, exist_ok=True)
    config = ["/opt/dssp/bin/mkdssp", "--min-pp-stretch", str(options.min_ppii)]
    dictionary_digest = None
    warnings = []
    with TemporaryDirectory() as temporary:
        workspace = Path(temporary)
        environment = native_environment(workspace)
        (workspace / f"input.{kind}").write_bytes(cleaned)
        if dictionary:
            with dictionary.open("rb") as stream:
                dictionary_data = stream.read(MAX_BYTES + 1)
            if not dictionary_data.strip() or len(dictionary_data) > MAX_BYTES:
                raise ValueError("字典不能为空，大小上限为 50 MiB。")
            (workspace / "custom.dic").write_bytes(dictionary_data)
            dictionary_digest = hashlib.sha256(dictionary_data).hexdigest()
            config.extend(("--mmcif-dictionary", "custom.dic"))
        annotated = config + ["--output-format", "mmcif"]
        for active, flag in (
            (options.accessibility, "--calculate-accessibility"),
            (options.write_loops, "--write-other"),
            (options.basic_cif, "--no-dssp-categories"),
        ):
            if active:
                annotated.append(flag)
        annotated.extend((f"input.{kind}", "annotated.cif"))
        with (output / "run.log").open("w", encoding="utf-8") as log:
            status = subprocess.run(
                annotated, cwd=workspace, env=environment, stdout=log, stderr=subprocess.STDOUT,
            ).returncode
            annotated_cif = workspace / "annotated.cif"
            if status or not annotated_cif.is_file() or annotated_cif.stat().st_size == 0:
                raise RuntimeError(f"DSSP 无法生成 mmCIF（状态 {status}），请查看 run.log。")
            shutil.copy2(annotated_cif, output / annotated_cif.name)
            if options.legacy:
                old = config + ["--output-format", "dssp", f"input.{kind}", "legacy.dssp"]
                status = subprocess.run(old, cwd=workspace, stdout=log, stderr=subprocess.STDOUT).returncode
                legacy_file = workspace / "legacy.dssp"
                if status or not legacy_file.is_file() or legacy_file.stat().st_size == 0:
                    warnings.append(f"旧版 DSSP 未生成（状态 {status}），请查看 run.log。")
                else:
                    shutil.copy2(legacy_file, output / legacy_file.name)
        if not options.basic_cif:
            export_tables(annotated_cif, output)
    provenance = {
        "input": source_name,
        "input_sha256": hashlib.sha256(coordinates).hexdigest(),
        "removed_pdb_lines": removed,
        "dictionary": dictionary.name if dictionary else None,
        "dictionary_sha256": dictionary_digest,
        "native_version": "4.5.8",
        "minimum_ppii": options.min_ppii,
        "accessibility": options.accessibility,
        "write_loops": options.write_loops,
        "suppress_dssp_categories": options.basic_cif,
        "include_legacy": options.legacy,
        "warnings": warnings,
    }
    (output / "provenance.json").write_text(
        json.dumps(provenance, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
