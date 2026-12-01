import sys
from pathlib import Path
from typing import Literal

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import analyze


class Options(BaseModel):
    topology: InputFilePath = Field(
        title="拓扑或结构文件", ftypes=["pdb", "ent", "gro", "psf", "prmtop", "parm7", "tpr"],
    )
    trajectory: InputFilePath = Field(
        title="轨迹文件", ftypes=["xtc", "trr", "dcd", "nc", "ncdf", "trj", "mdcrd", "xyz"],
    )
    selection: str = Field(default="protein and name CA", title="MDAnalysis 原子选择")
    reference: Literal["first", "last", "average"] = Field(default="first", title="参考结构")
    align: bool = Field(default=True, title="将选区叠合到参考结构")
    step: int = Field(default=1, ge=1, le=10000, title="取帧间隔")
    rmsd: bool = Field(default=True, title="均方根偏差（RMSD）")
    rmsf: bool = Field(default=True, title="均方根波动（RMSF）")
    rg: bool = Field(default=True, title="质量加权回转半径（Rg）")
    output_dir: OutputDirectory = Field(default="./output", title="结果目录")


def main(options: Options) -> int:
    analyze(
        options,
        Path(options.topology.get_full_path()),
        Path(options.trajectory.get_full_path()),
        Path(options.output_dir.get_full_path()),
    )
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
