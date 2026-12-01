import sys
from pathlib import Path
from typing import Literal, Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import read_sequence, write_geometry


class Options(BaseModel):
    sequence: str = Field(default="", title="教学用短肽序列或单条 FASTA", multiline=True)
    sequence_file: Optional[InputFilePath] = Field(
        default=None, title="或上传含单条序列的文本文件", ftypes=["fasta", "fa", "txt"]
    )
    conformation: Literal["extended", "alpha-helix", "beta-strand"] = Field(
        default="extended", title="构象预设"
    )
    add_terminal_oxt: bool = Field(default=True, title="添加羧基端 OXT 氧原子")
    output_dir: OutputDirectory = Field(default="./output", title="输出目录")


def main(options: Options) -> int:
    upload = Path(options.sequence_file.get_full_path()) if options.sequence_file else None
    label, sequence = read_sequence(options.sequence, upload)
    write_geometry(
        label, sequence, options.conformation, options.add_terminal_oxt,
        Path(options.output_dir.get_full_path()),
    )
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
