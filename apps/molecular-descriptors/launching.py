import sys
from pathlib import Path
from typing import Literal, Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import calculate


class Options(BaseModel):
    smiles_text: str = Field(default="", title="粘贴 SMILES（每行一个分子）", multiline=True)
    smiles_file: Optional[InputFilePath] = Field(
        default=None, title="或上传 SMILES 文件", ftypes=["txt", "smi", "csv", "tsv", "smiles"]
    )
    descriptor_set: Literal["all", "physicochemical", "drug-likeness", "fingerprints"] = Field(
        default="all", title="描述符集合"
    )
    output_dir: OutputDirectory = Field(default="./output", title="结果目录")


def main(options: Options) -> int:
    source = Path(options.smiles_file.get_full_path()) if options.smiles_file else None
    calculate(options.smiles_text, source, options.descriptor_set, Path(options.output_dir.get_full_path()))
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
