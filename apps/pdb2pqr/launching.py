import sys
from pathlib import Path
from typing import Literal, Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import convert

ForceField = Literal["PARSE", "AMBER", "CHARMM", "PEOEPB", "SWANSON", "TYL06"]


class Options(BaseModel):
    structure_file: Optional[InputFilePath] = Field(
        default=None, title="生物分子结构", ftypes=["pdb", "ent", "cif", "mmcif", "gz"],
    )
    pdb_id: str = Field(default="", title="或输入 RCSB PDB 编号")
    force_field: ForceField = Field(default="PARSE", title="力场")
    use_propka: bool = Field(default=False, title="用 PROPKA 估算质子化状态")
    ph: float = Field(default=7.0, ge=0, le=14, title="启用 PROPKA 时的 pH")
    keep_chain: bool = Field(default=False, title="保留链标识")
    drop_water: bool = Field(default=False, title="移除水分子")
    debump: bool = Field(default=True, title="消除空间碰撞")
    optimize_hydrogens: bool = Field(default=True, title="优化氢键网络")
    include_header: bool = Field(default=False, title="在 PQR 保留原始文件头")
    whitespace: bool = Field(default=False, title="用空格分隔 PQR 字段")
    output_dir: OutputDirectory = Field(default="./output", title="结果目录")


def main(options: Options) -> int:
    uploaded = Path(options.structure_file.get_full_path()) if options.structure_file else None
    convert(options, uploaded, Path(options.output_dir.get_full_path()))
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
