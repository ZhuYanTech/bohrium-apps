import sys
from pathlib import Path
from typing import Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import convert


class Options(BaseModel):
    mol2_text: str = Field(default="", title="粘贴 MOL2 内容", multiline=True)
    mol2_file: Optional[InputFilePath] = Field(default=None, title="或上传 MOL2 文件", ftypes=["mol2"])
    job_name: str = Field(default="MOL2 to SMILES batch", title="任务名称")
    output_dir: OutputDirectory = Field(default="./output", title="结果目录")


def main(options: Options) -> int:
    source = Path(options.mol2_file.get_full_path()) if options.mol2_file else None
    convert(options.mol2_text, source, options.job_name, Path(options.output_dir.get_full_path()))
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
