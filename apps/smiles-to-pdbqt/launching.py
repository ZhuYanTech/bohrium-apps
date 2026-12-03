import sys
from pathlib import Path
from typing import Literal, Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import run


class Options(BaseModel):
    text: str = Field(default="",multiline=True,title="逐行 SMILES")
    input_file: Optional[InputFilePath] = Field(default=None,ftypes=["smi","smiles","txt"],title="或上传 SMILES")

    config: str = Field(default="{}",multiline=True,title="Meeko 设置（JSON）")
    output_dir: OutputDirectory = Field(default="./output", title="结果目录")


def main(options: Options) -> int:
    run(options, Path(options.output_dir.get_full_path()))
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
