import sys
from pathlib import Path
from typing import Literal, Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import run


class Options(BaseModel):
    smiles_text: str = Field(default="",multiline=True,title="SMILES 或表格文本")
    smiles_file: Optional[InputFilePath] = Field(default=None,ftypes=["txt","csv","tsv","smi","smiles"],title="或上传 SMILES 文件")
    add_hydrogens: bool = Field(default=True,title="添加氢原子")
    optimize: bool = Field(default=True,title="优化三维几何")
    output_dir: OutputDirectory = Field(default="./output", title="结果目录")


def main(options: Options) -> int:
    run(options, Path(options.output_dir.get_full_path()))
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
