import sys
from pathlib import Path
from typing import Literal, Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import annotate


class Options(BaseModel):
    structure: Optional[InputFilePath] = Field(
        default=None, title="结构文件", ftypes=["pdb", "ent", "cif", "mmcif", "pdbx", "gz"],
    )
    pdb_id: str = Field(default="", title="或输入 RCSB PDB 编号")
    dictionary: Optional[InputFilePath] = Field(
        default=None, title="自定义 mmCIF 字典", ftypes=["dic", "cif", "mmcif"],
    )
    min_ppii: Literal[2, 3] = Field(default=3, title="PPII 最短残基数")
    accessibility: bool = Field(default=False, title="计算溶剂可及面积")
    write_loops: bool = Field(default=False, title="写入环区 OTHER 标注")
    basic_cif: bool = Field(default=False, title="省略 DSSP 详细类别")
    legacy: bool = Field(default=True, title="同时导出旧版 DSSP 文件")
    output_dir: OutputDirectory = Field(default="./output", title="输出目录")


def main(options: Options) -> int:
    source = Path(options.structure.get_full_path()) if options.structure else None
    dictionary = Path(options.dictionary.get_full_path()) if options.dictionary else None
    annotate(options, source, dictionary, Path(options.output_dir.get_full_path()))
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
