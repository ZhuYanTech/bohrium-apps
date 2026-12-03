import sys
from pathlib import Path
from typing import Literal, Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import convert_file


class Options(BaseModel):
    sequence: str = Field(default="", multiline=True, title="RNA 序列或 FASTA 文本")
    sequence_file: Optional[InputFilePath] = Field(
        default=None, title="或上传 RNA 序列文件", ftypes=["txt", "fasta", "fa", "fas", "seq"]
    )
    output_case: Literal["upper", "lower", "preserve"] = Field(default="upper", title="输出序列大小写")
    wrap: Literal["80", "60", "none"] = Field(default="80", title="FASTA 换行宽度")
    validate_input: bool = Field(default=True, title="验证输入序列字符")
    add_header_prefix: bool = Field(default=True, title="为标题添加 dna_ 前缀")
    output_dir: OutputDirectory = Field(default="./output", title="输出目录")


def main(options: Options) -> int:
    upload = Path(options.sequence_file.get_full_path()) if options.sequence_file else None
    convert_file(
        options.sequence,
        upload,
        options.output_case,
        options.wrap,
        options.validate_input,
        options.add_header_prefix,
        Path(options.output_dir.get_full_path()),
    )
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
