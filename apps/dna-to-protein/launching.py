import sys
from pathlib import Path
from typing import Literal, Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import translate_file


class Options(BaseModel):
    sequence: str = Field(default="", multiline=True, title="DNA 序列或 FASTA 文本")
    sequence_file: Optional[InputFilePath] = Field(
        default=None, title="或上传 DNA 序列文件", ftypes=["txt", "fasta", "fa", "fas", "seq"]
    )
    reading_frame: Literal["1", "2", "3", "all6"] = Field(default="1", title="读框")
    genetic_code: Literal["1", "2", "3", "11"] = Field(default="1", title="遗传密码表（NCBI 编号）")
    stop_handling: Literal["asterisk", "x", "truncate"] = Field(default="asterisk", title="终止密码子")
    start_at_atg: bool = Field(default=False, title="从首个同读框 ATG 开始")
    minimum_length: Literal["0", "10", "50", "100"] = Field(default="0", title="最少氨基酸数（0 为不限）")
    output_dir: OutputDirectory = Field(default="./output", title="输出目录")


def main(options: Options) -> int:
    upload = Path(options.sequence_file.get_full_path()) if options.sequence_file else None
    translate_file(
        options.sequence,
        upload,
        options.reading_frame,
        int(options.genetic_code),
        options.stop_handling,
        options.start_at_atg,
        int(options.minimum_length),
        Path(options.output_dir.get_full_path()),
    )
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
