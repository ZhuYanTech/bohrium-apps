import sys
from pathlib import Path
from typing import Literal, Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import run


class Options(BaseModel):
    text: str = Field(default="", multiline=True, title="CSV 或 TSV 文本")
    table_file: Optional[InputFilePath] = Field(default=None, ftypes=["csv","tsv","txt"], title="或上传表格文件")
    delimiter: Literal["auto","comma","semicolon","tab","pipe"] = Field(default="auto", title="分隔符")
    header: bool = Field(default=True, title="第一行为表头")
    quote: Literal["double","single","none"] = Field(default="double", title="引用字符")
    id_column: str = Field(default="1", title="标题列名或编号")
    sequence_column: str = Field(default="2", title="序列列名或编号")
    wrap: Literal["none","60","80"] = Field(default="80", title="FASTA 换行宽度")
    output_case: Literal["preserve","upper","lower"] = Field(default="preserve", title="序列大小写")
    prefix: str = Field(default="", title="标题前缀")
    remove_spaces: bool = Field(default=True, title="移除序列中的空白")
    output_dir: OutputDirectory = Field(default="./output", title="结果目录")


def main(options: Options) -> int:
    run(options, Path(options.output_dir.get_full_path()))
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
