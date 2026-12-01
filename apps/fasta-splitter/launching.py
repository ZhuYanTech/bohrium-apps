import sys
from pathlib import Path
from typing import Literal, Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import split_fasta


class Options(BaseModel):
    fasta_file: Optional[InputFilePath] = Field(
        default=None, title="FASTA 文件", ftypes=["txt", "fasta", "fa", "fas", "fna", "faa"],
    )
    fasta_text: str = Field(default="", title="或粘贴 FASTA 正文", multiline=True)
    split_mode: Literal["count", "parts", "length", "individual"] = Field(
        default="count", title="拆分方式（按条数 / 指定份数 / 按长度 / 每条单独）",
    )
    records_per_file: int = Field(default=1, ge=1, le=10_000, title="按条数：每份记录数")
    number_of_files: int = Field(default=2, ge=1, le=10_000, title="指定份数：目标文件数")
    max_length: int = Field(default=100_000, ge=1, le=10_000_000, title="按长度：每份最大字符数")
    naming: Literal["numbered", "sequential", "header"] = Field(
        default="numbered", title="命名方式（补零编号 / 连续编号 / 首条标题）",
    )
    prefix: str = Field(default="fasta", title="文件名前缀")
    include_summary: bool = Field(default=True, title="输出摘要文件")
    preserve_headers: bool = Field(default=True, title="保留原始标题")
    output_dir: OutputDirectory = Field(default="./output", title="结果目录")


def main(options: Options) -> int:
    source = Path(options.fasta_file.get_full_path()) if options.fasta_file else None
    split_fasta(options, source, Path(options.output_dir.get_full_path()))
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
