import sys
from pathlib import Path
from typing import Literal, Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import run


class Options(BaseModel):
    mobile: InputFilePath = Field(ftypes=["pdb","ent","cif","mmcif","gz"],title="移动结构")
    reference: InputFilePath = Field(ftypes=["pdb","ent","cif","mmcif","gz"],title="参考结构")
    mode: Literal["monomer","complex"] = Field(default="monomer",title="结构比对模式")
    molecule: Literal["auto","protein","RNA"] = Field(default="auto",title="代表原子规则")
    fast: bool = Field(default=False,title="快速比对")
    output_dir: OutputDirectory = Field(default="./output", title="结果目录")


def main(options: Options) -> int:
    run(options, Path(options.output_dir.get_full_path()))
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
