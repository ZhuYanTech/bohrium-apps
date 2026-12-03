import sys
from pathlib import Path
from typing import Literal, Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import run


class Options(BaseModel):
    structure: InputFilePath = Field(ftypes=["pdb","ent","cif","mmcif","gz"],title="已有三维结构")
    min_radius: float = Field(default=3.4,ge=1.0,le=15.0,title="最小 Alpha 球半径（Å）")
    max_radius: float = Field(default=6.2,ge=1.1,le=30.0,title="最大 Alpha 球半径（Å）")
    min_spheres: int = Field(default=15,ge=1,le=500,title="每个口袋最少 Alpha 球数")
    output_dir: OutputDirectory = Field(default="./output", title="结果目录")


def main(options: Options) -> int:
    run(options, Path(options.output_dir.get_full_path()))
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
