import sys
from pathlib import Path
from typing import Literal, Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import run


class Options(BaseModel):
    text: str = Field(default="", multiline=True, title="序列或 FASTA 文本")
    sequence_file: Optional[InputFilePath] = Field(default=None, ftypes=["txt", "fasta", "fa", "fas", "faa", "fna"], title="或上传序列文件")
    rules: Literal["all","common","custom"] = Field(default="all",title="切割规则范围")
    names: str = Field(default="trypsin, lysc",title="自定义规则名称列表")
    output_dir: OutputDirectory = Field(default="./output", title="结果目录")


def main(options: Options) -> int:
    run(options, Path(options.output_dir.get_full_path()))
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
