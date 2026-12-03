import sys
from pathlib import Path
from typing import Literal, Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import run


class Options(BaseModel):
    text: str = Field(default="", multiline=True, title="序列或 FASTA 文本")
    sequence_file: Optional[InputFilePath] = Field(default=None, ftypes=["txt", "fasta", "fa", "fas", "faa", "fna"], title="或上传序列文件")
    method: Literal["high","medium","low","custom","random","declining"] = Field(default="high", title="质量分数方式")
    custom: int = Field(default=30, ge=0, le=40, title="自定义质量值")
    seed: int = Field(default=0, title="随机种子")
    output_dir: OutputDirectory = Field(default="./output", title="结果目录")


def main(options: Options) -> int:
    run(options, Path(options.output_dir.get_full_path()))
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
