import sys
from pathlib import Path
from typing import Literal, Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import run


class Options(BaseModel):
    text: str = Field(default="", multiline=True, title="序列或 FASTA 文本")
    sequence_file: Optional[InputFilePath] = Field(default=None, ftypes=["txt", "fasta", "fa", "fas", "faa", "fna"], title="或上传序列文件")
    minimum_nt: int = Field(default=75, ge=3, le=1000000, title="最短长度（nt）")
    table: int = Field(default=1, ge=1, le=33, title="NCBI 遗传密码表编号")
    start_mode: Literal["atg","table","any"] = Field(default="atg", title="起始密码子模式")
    strand: Literal["both","forward","reverse"] = Field(default="both", title="链方向")
    skip_nested: bool = Field(default=False, title="隐藏嵌套 ORF")
    first: int = Field(default=1, ge=1, title="区间起始")
    last: int = Field(default=0, ge=0, title="区间结束（0 即末端）")
    output_dir: OutputDirectory = Field(default="./output", title="结果目录")


def main(options: Options) -> int:
    run(options, Path(options.output_dir.get_full_path()))
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
