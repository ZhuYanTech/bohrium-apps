import sys
from pathlib import Path
from typing import Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import convert


class Options(BaseModel):
    smiles_text: str = Field(default="", title="粘贴 SMILES（每行一个条目）", multiline=True)
    smiles_file: Optional[InputFilePath] = Field(
        default=None,
        title="或上传 SMILES 文件",
        ftypes=["txt", "csv", "tsv", "smi", "smiles"],
    )
    add_hydrogens: bool = Field(default=True, title="添加显式氢")
    optimize_geometry: bool = Field(default=True, title="优化几何构型（UFF）")
    output_dir: OutputDirectory = Field(default="./output", title="结果目录")


def main(options: Options) -> int:
    source = Path(options.smiles_file.get_full_path()) if options.smiles_file else None
    convert(
        options.smiles_text,
        source,
        options.add_hydrogens,
        options.optimize_geometry,
        Path(options.output_dir.get_full_path()),
    )
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
