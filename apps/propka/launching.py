from pathlib import Path
import sys
from typing import Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import run


class Options(BaseModel):
    structure: Optional[InputFilePath] = Field(default=None, title="结构文件", ftypes=["pdb", "ent", "cif", "mmcif"])
    pdb_id: str = Field(default="", title="四位 PDB 编号")
    chains: str = Field(default="", title="限制到指定链")
    titrate_only: str = Field(default="", title="只滴定指定残基")
    show_coupled: bool = Field(default=False, title="显示耦合残基")
    keep_protons: bool = Field(default=False, title="保留输入质子")
    ph: float = Field(default=7.0, title="目标 pH", ge=0, le=14)
    window_min: float = Field(default=0.0, title="折叠曲线显示下限", ge=0, le=14)
    window_max: float = Field(default=14.0, title="折叠曲线显示上限", ge=0, le=14)
    window_step: float = Field(default=1.0, title="折叠曲线显示步长", ge=0.01, le=14)
    grid_min: float = Field(default=0.0, title="稳定性计算下限", ge=0, le=14)
    grid_max: float = Field(default=14.0, title="稳定性计算上限", ge=0, le=14)
    grid_step: float = Field(default=0.1, title="稳定性计算步长", ge=0.01, le=14)
    output_dir: OutputDirectory = Field(default="./output", title="输出目录")


def main(options: Options) -> int:
    upload = Path(options.structure.get_full_path()) if options.structure is not None else None
    run(options, upload, Path(options.output_dir.get_full_path()))
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
