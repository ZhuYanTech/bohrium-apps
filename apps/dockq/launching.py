import sys
from pathlib import Path
from typing import Literal, Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import run


class Options(BaseModel):
    model: InputFilePath = Field(ftypes=["pdb","ent","cif","mmcif","gz"],title="已有模型结构")
    native: InputFilePath = Field(ftypes=["pdb","ent","cif","mmcif","gz"],title="参考结构")
    mapping: str = Field(default="",title="链映射，如 AB:HL")
    mode: Literal["complex","peptide","small-molecule"] = Field(default="complex",title="评分类型")
    no_align: bool = Field(default=False,title="按残基编号而非序列比对")
    mismatches: int = Field(default=0,ge=0,le=100,title="允许的残基不匹配数")
    output_dir: OutputDirectory = Field(default="./output", title="结果目录")


def main(options: Options) -> int:
    run(options, Path(options.output_dir.get_full_path()))
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
