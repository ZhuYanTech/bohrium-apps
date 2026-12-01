from pathlib import Path
import sys
from typing import Literal, Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import repair


class Options(BaseModel):
    structure: Optional[InputFilePath] = Field(
        default=None, title="结构文件", ftypes=["pdb", "ent", "cif", "mmcif", "pdbx", "gz"]
    )
    pdb_id: str = Field(default="", title="或输入 RCSB PDB 编号")
    heterogens: Literal["all", "water", "none"] = Field(
        default="all", title="杂原子组分（all 保留全部、water 仅保留水、none 全部移除）"
    )
    add_residues: bool = Field(default=False, title="补全缺失残基")
    add_heavy_atoms: bool = Field(default=True, title="补全缺失重原子")
    add_hydrogens: bool = Field(default=True, title="补加氢原子")
    ph: float = Field(default=7.0, ge=0, le=14, title="补氢所用 pH")
    replace_nonstandard: bool = Field(default=False, title="替换可识别的非标准残基")
    remove_chains: str = Field(default="", title="移除链（逗号分隔的链标识）")
    output_format: Literal["pdb", "mmcif"] = Field(default="pdb", title="输出格式（pdb 或 mmcif）")
    output_dir: OutputDirectory = Field(default="./output", title="输出目录")


def main(options: Options) -> int:
    selected_file = Path(options.structure.get_full_path()) if options.structure else None
    repair(options, selected_file, Path(options.output_dir.get_full_path()))
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
