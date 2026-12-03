import sys
from pathlib import Path
from typing import Literal, Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import run


class Options(BaseModel):
    structure: InputFilePath = Field(ftypes=["pdb","ent"], title="配体或小肽 PDB 文件")
    proximity: bool = Field(default=True, title="推断邻近原子之间的键")
    remove_hydrogens: bool = Field(default=True, title="移除氢原子")
    output_dir: OutputDirectory = Field(default="./output", title="结果目录")


def main(options: Options) -> int:
    run(options, Path(options.output_dir.get_full_path()))
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
