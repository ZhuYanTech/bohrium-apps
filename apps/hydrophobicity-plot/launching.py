import sys
from pathlib import Path
from typing import Literal, Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import make_profiles, read_proteins


class Options(BaseModel):
    sequence: str = Field(default="", multiline=True, title="蛋白质序列或 FASTA 文本")
    sequence_file: Optional[InputFilePath] = Field(
        default=None, title="或上传序列文件或 PDB", ftypes=["txt", "fasta", "fa", "fas", "pdb"]
    )
    pdb_id: str = Field(default="", title="或输入四位 RCSB PDB 编号")
    window: int = Field(default=9, ge=5, le=21, title="滑动窗口（5 至 21 的奇数）")
    scale: Literal[
        "Eisenberg", "Sweet", "Fauchere", "AbrahamLeo", "Roseman", "Janin", "Rose",
        "Miyazawa", "BlackMould", "Aboderin", "Wilson", "Cowan3.4", "Cowan7.5",
        "HoppWoods", "Parker", "BullBreese", "Guy"
    ] = Field(default="Eisenberg", title="疏水性量表")
    output_dir: OutputDirectory = Field(default="./output", title="输出目录")


def main(options: Options) -> int:
    upload = Path(options.sequence_file.get_full_path()) if options.sequence_file else None
    records = read_proteins(options.sequence, upload, options.pdb_id)
    make_profiles(records, options.window, options.scale, Path(options.output_dir.get_full_path()))
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
