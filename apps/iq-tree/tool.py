import gzip
import json
import re
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory


MAX_BYTES = 50 * 1024 * 1024
MODEL_EXPRESSION = re.compile(r"[A-Za-z0-9_+.,{}-]{1,160}")


def infer_tree(options, source: Path | None, destination: Path) -> None:
    text = options.alignment_text.strip()
    if (source is None) == (not text):
        raise ValueError("请在上传和粘贴中选择一种输入方式。")
    if source is None:
        alignment = text.encode("utf-8")
    else:
        reader = gzip.open if source.suffix.lower() == ".gz" else open
        with reader(source, "rb") as stream:
            alignment = stream.read(MAX_BYTES + 1)
    if not alignment.strip() or len(alignment) > MAX_BYTES:
        raise ValueError("请提供有效的比对数据。解压后大小上限为 50 MiB。")
    model = options.model.strip()
    if not MODEL_EXPRESSION.fullmatch(model):
        raise ValueError("请输入有效的替换模型，如 MFP、GTR+F+I+G4 或 LG+G4。")
    for name, number in (("超快速自举", options.bootstrap), ("SH-aLRT", options.sh_alrt)):
        if number and not 1000 <= number <= 10000:
            raise ValueError(f"{name}次数应为 0 或 1000–10000。")

    destination.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory() as temporary:
        workspace = Path(temporary)
        (workspace / "alignment.txt").write_bytes(alignment)
        args = ["iqtree3", "-s", "alignment.txt", "-m", model, "-T", "1", "--prefix", "tree"]
        if options.sequence_type != "auto":
            args.extend(("-st", options.sequence_type))
        if options.bootstrap:
            args.extend(("-B", str(options.bootstrap)))
        if options.sh_alrt:
            args.extend(("--alrt", str(options.sh_alrt)))
        if options.seed is not None:
            args.extend(("--seed", str(options.seed)))
        (destination / "command.json").write_text(
            json.dumps(args, indent=2) + "\n", encoding="utf-8"
        )
        with (destination / "run.log").open("w", encoding="utf-8") as log:
            completed = subprocess.run(args, cwd=workspace, stdout=log, stderr=subprocess.STDOUT)
        if completed.returncode:
            raise RuntimeError(f"IQ-TREE 返回状态 {completed.returncode}，请查看 run.log。")
        selection_only = model.upper().split("+", 1)[0] in {"TESTONLY", "MF"}
        expected = ["tree.iqtree", "tree.model.gz"] if selection_only else ["tree.treefile"]
        if not any((workspace / name).is_file() and (workspace / name).stat().st_size for name in expected):
            raise RuntimeError("IQ-TREE 未生成所选模式的预期结果，请查看 run.log。")
        for result in workspace.glob("tree.*"):
            if result.is_file():
                shutil.copy2(result, destination / result.name)
