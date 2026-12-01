import sys
from pathlib import Path
from typing import Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import run_analysis


class Options(BaseModel):
    sequence: str = Field(default="", multiline=True, title="蛋白质序列或 FASTA 文本")
    sequence_file: Optional[InputFilePath] = Field(
        default=None, title="或上传蛋白质序列文件", ftypes=["txt", "fasta", "fa", "fas"]
    )
    ph: float = Field(default=7.0, ge=0.0, le=14.0, title="估算净电荷所用 pH")
    output_dir: OutputDirectory = Field(default="./output", title="输出目录")


def main(options: Options) -> int:
    upload = Path(options.sequence_file.get_full_path()) if options.sequence_file else None
    run_analysis(options.sequence, upload, options.ph, Path(options.output_dir.get_full_path()))
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
