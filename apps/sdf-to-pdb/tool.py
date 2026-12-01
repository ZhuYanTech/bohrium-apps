import re
import subprocess
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory

MAX_INPUT_BYTES = 50 * 1024 * 1024


def read_input(upload: Path | None, pasted: str) -> str:
    if bool(upload) == bool(pasted.strip()):
        raise ValueError("请选择一种输入方式：上传结构文件或粘贴结构文本。")
    if upload is not None:
        with upload.open("rb") as stream:
            content = stream.read(MAX_INPUT_BYTES + 1)
    else:
        content = pasted.encode("utf-8")
    if len(content) > MAX_INPUT_BYTES:
        raise ValueError("输入大小不能超过 50 MiB。")
    return content.decode("utf-8-sig")


def convert_molecule(block: str, directory: Path, options) -> tuple[list[str], list[str], str]:
    source = directory / "input.mol"
    result = directory / "native.pdb"
    result.unlink(missing_ok=True)
    source.write_text(block.rstrip("\n") + "\n", encoding="utf-8")
    command = ["obabel", "-imol", str(source), "-opdb", "-O", str(result)]
    if options.add_hydrogens:
        command.append("-h")
    if options.generate_3d:
        command.append("--gen3d")
    process = subprocess.run(command, capture_output=True, text=True, timeout=120)
    diagnostic = process.stderr.strip()
    if process.returncode != 0 or not result.is_file():
        raise ValueError(f"Open Babel 转换失败：{diagnostic}")
    lines = result.read_text(encoding="utf-8", errors="replace").splitlines()
    atoms = [line for line in lines if line.startswith(("ATOM  ", "HETATM"))]
    bonds = [line for line in lines if line.startswith("CONECT")]
    if not atoms:
        raise ValueError(f"未生成任何坐标记录：{diagnostic}")
    return atoms, bonds, diagnostic


def format_molecule(
    atoms: list[str],
    bonds: list[str],
    first_serial: int,
    chain: str,
    residue: str,
    residue_number: int,
    options,
) -> list[str]:
    if first_serial + len(atoms) - 1 > 99999 or residue_number > 9999:
        raise ValueError("所选布局超出 PDB 定宽原子序号或残基编号范围。")
    coordinates = [
        (float(line[30:38]), float(line[38:46]), float(line[46:54])) for line in atoms
    ]
    center = (
        tuple(sum(axis) / len(atoms) for axis in zip(*coordinates))
        if options.center
        else (0.0, 0.0, 0.0)
    )
    record = "ATOM  " if options.record_type == "atom" else "HETATM"
    serials = {}
    output = []
    for index, (line, position) in enumerate(zip(atoms, coordinates), start=first_serial):
        serials[int(line[6:11])] = index
        xyz = [f"{value - origin:8.3f}" for value, origin in zip(position, center)]
        if any(len(value) != 8 for value in xyz):
            raise ValueError("所选坐标超出 PDB 定宽坐标范围。")
        output.append(
            f"{record}{index:5}{line[11:17]}{residue:>3} {chain}{residue_number:4}"
            f"    {''.join(xyz)}{line[54:]}"
        )
    if options.include_conect:
        for line in bonds:
            numbers = [
                int(line[index:index + 5])
                for index in range(6, len(line), 5)
                if line[index:index + 5].strip()
            ]
            if numbers and all(number in serials for number in numbers):
                output.append("CONECT" + "".join(f"{serials[number]:5}" for number in numbers))
    return output


def convert(options, upload: Path | None, output: Path) -> None:
    content = read_input(upload, options.structure_text).replace("\r\n", "\n")
    blocks = [block.removeprefix("\n") if index else block
              for index, block in enumerate(re.split(r"^\$\$\$\$[ \t]*$", content, flags=re.M))
              if block.strip()]
    if not blocks:
        raise ValueError("没有找到分子记录。")
    layout = options.multiple_molecules
    chain = options.chain_id.strip().upper()
    residue = options.residue_name.strip().upper()
    if not re.fullmatch(r"[A-Z]", chain) or not re.fullmatch(r"[A-Z0-9]{1,3}", residue):
        raise ValueError("链标识须为单个字母，残基名须为 1–3 个字母或数字。")
    if layout == "chains" and ord(chain) + len(blocks) - 1 > ord("Z"):
        raise ValueError("分子数量超出从指定链标识到 Z 的可用范围。")
    header = [
        f"HEADER    CONVERTED STRUCTURE                     {date.today():%d-%b-%y}".upper(),
        "TITLE     SDF OR MOL TO PDB CONVERSION",
        "COMPND    INPUT MOLECULE RECORDS",
        "SOURCE    USER-PROVIDED STRUCTURE",
        "KEYWDS    STRUCTURE CONVERSION",
    ] if options.include_header else []
    report = [
        f"molecules: {len(blocks)}", f"layout: {layout}", f"record_type: {options.record_type}",
        f"center: {options.center}", f"hydrogens: {options.add_hydrogens}", f"generate_3d: {options.generate_3d}",
    ]
    output.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory() as temporary:
        directory = Path(temporary)
        serial = 1
        pdb_lines = header
        connectivity = []
        for index, block in enumerate(blocks, start=1):
            atoms, bonds, diagnostic = convert_molecule(block, directory, options)
            model = layout == "models" and len(blocks) > 1
            molecule_chain = chr(ord(chain) + index - 1) if layout == "chains" else chain
            formatted = format_molecule(
                atoms, bonds, 1 if model else serial, molecule_chain, residue,
                index if layout == "residues" else 1, options
            )
            if model:
                pdb_lines.extend([f"MODEL     {index:4}", *formatted, "ENDMDL"])
            else:
                pdb_lines.extend(line for line in formatted if not line.startswith("CONECT"))
                connectivity.extend(line for line in formatted if line.startswith("CONECT"))
            serial += len(atoms)
            report.append(f"record {index}: {len(atoms)} atoms, {len(bonds)} CONECT lines")
            if diagnostic:
                report.append(diagnostic)
        pdb_lines.extend([*connectivity, "END"])
    (output / "converted.pdb").write_text("\n".join(pdb_lines) + "\n", encoding="ascii")
    (output / "conversion-log.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
