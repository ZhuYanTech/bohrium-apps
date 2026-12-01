import sys
from pathlib import Path
from typing import Literal, Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import convert


class Options(BaseModel):
    structure_file: Optional[InputFilePath] = Field(default=None, title="SDF 或 MOL 文件", ftypes=["sdf", "sd", "mol"])
    structure_text: str = Field(default="", title="或粘贴 SDF / MOL 文本", multiline=True)
    include_header: bool = Field(default=True, title="写入 PDB 头部")
    include_conect: bool = Field(default=True, title="写入 CONECT 键连接记录")
    chain_id: str = Field(default="A", title="链标识（A–Z 单字母）")
    residue_name: str = Field(default="UNL", title="残基名（1–3 个字母或数字）")
    record_type: Literal["auto", "hetatm", "atom"] = Field(default="auto", title="原子记录类型")
    multiple_molecules: Literal["models", "chains", "residues"] = Field(
        default="models", title="多分子布局（模型、不同链或同链不同残基）"
    )
    center: bool = Field(default=False, title="将各分子质心移至原点")
    add_hydrogens: bool = Field(default=False, title="补加显式氢原子")
    generate_3d: bool = Field(default=False, title="生成三维坐标")
    output_dir: OutputDirectory = Field(default="./output", title="结果目录")


def main(options: Options) -> int:
    source = Path(options.structure_file.get_full_path()) if options.structure_file else None
    convert(options, source, Path(options.output_dir.get_full_path()))
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
