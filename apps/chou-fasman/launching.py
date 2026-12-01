import sys
from pathlib import Path
from typing import Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import read_proteins, write_predictions


class Options(BaseModel):
    sequence: str = Field(default="", title="蛋白质序列或 FASTA 文本", multiline=True)
    sequence_file: Optional[InputFilePath] = Field(
        default=None, title="或上传序列文件", ftypes=["txt", "fasta", "fa", "fas"]
    )
    pdb_ids: str = Field(default="", title="或输入 RCSB PDB 编号（逗号分隔）")
    output_dir: OutputDirectory = Field(default="./output", title="输出目录")


def main(options: Options) -> int:
    upload = Path(options.sequence_file.get_full_path()) if options.sequence_file else None
    records = read_proteins(options.sequence, upload, options.pdb_ids)
    write_predictions(records, Path(options.output_dir.get_full_path()))
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
