import gzip
import re
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen

STRUCTURE_FORMATS = {".pdb", ".ent", ".cif", ".mmcif"}
MAX_BYTES = 1024 * 1024


def read_coordinates(path: Path | None, pdb_id: str) -> tuple[bytes, str]:
    identifier = pdb_id.strip().upper()
    if (path is None) == (not identifier):
        raise ValueError("请上传结构文件或输入四位 RCSB PDB 编号，两者选一。")
    if path is None:
        if not re.fullmatch(r"[0-9][A-Z0-9]{3}", identifier):
            raise ValueError("RCSB PDB 编号须为四位字母或数字，且以数字开头。")
        suffix = ".cif"
        with urlopen(f"https://files.rcsb.org/download/{identifier}.cif", timeout=30) as stream:
            raw = stream.read(MAX_BYTES + 1)
    else:
        gzipped = path.suffix.lower() == ".gz"
        suffix = (Path(path.stem).suffix if gzipped else path.suffix).lower()
        if suffix not in STRUCTURE_FORMATS:
            raise ValueError("结构格式须为 PDB、ENT、CIF 或 mmCIF，可用 gzip 压缩。")
        opener = gzip.open if gzipped else open
        with opener(path, "rb") as stream:
            raw = stream.read(MAX_BYTES + 1)
    if not raw.strip() or len(raw) > MAX_BYTES:
        raise ValueError("结构须包含坐标，解压后上限为 1 MiB。")
    if suffix in {".pdb", ".ent"}:
        raw = raw.strip(b"\r\n") + b"\n"
    normalized_suffix = ".pdb" if suffix in {".pdb", ".ent"} else ".cif"
    return raw, normalized_suffix


def convert(options, uploaded: Path | None, output: Path) -> None:
    coordinates, suffix = read_coordinates(uploaded, options.pdb_id)
    output.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory() as workdir:
        folder = Path(workdir)
        source = folder / f"structure{suffix}"
        pqr = folder / "result.pqr"
        source.write_bytes(coordinates)
        cli = shutil.which("pdb2pqr")
        if cli is None:
            raise RuntimeError("镜像中缺少 PDB2PQR 命令。")
        command = [cli, f"--ff={options.force_field}"]
        if options.use_propka:
            command.extend(["--titration-state-method=propka", f"--with-ph={options.ph:g}"])
        for enabled, flag in (
            (options.keep_chain, "--keep-chain"),
            (options.drop_water, "--drop-water"),
            (not options.debump, "--nodebump"),
            (not options.optimize_hydrogens, "--noopt"),
            (options.include_header, "--include-header"),
            (options.whitespace, "--whitespace"),
        ):
            if enabled:
                command.append(flag)
        command.extend([str(source), str(pqr)])
        log = output / "pdb2pqr.log"
        with log.open("w", encoding="utf-8") as stream:
            result = subprocess.run(
                command, cwd=folder, stdout=stream, stderr=subprocess.STDOUT, timeout=900, check=False,
            )
        if result.returncode or not pqr.is_file() or not pqr.stat().st_size:
            detail = log.read_text(encoding="utf-8", errors="replace").splitlines()[-10:]
            print("\n".join(detail), file=sys.stderr)
            raise RuntimeError("PDB2PQR 未生成有效的 PQR，请检查日志和结构。")
        shutil.copyfile(pqr, output / "result.pqr")
