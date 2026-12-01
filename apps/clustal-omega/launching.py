import sys
from pathlib import Path
from typing import Literal, Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import align

SequenceFormat = Literal["fasta", "clustal", "phylip", "msf", "stockholm", "selex", "vienna"]
InputFormat = Literal["auto", "fasta", "clustal", "phylip", "msf", "stockholm", "selex", "vienna"]
SEQUENCE_EXTENSIONS = [
    "fa", "fasta", "fas", "fna", "faa", "a2m", "aln", "clustal", "phy",
    "phylip", "msf", "sto", "stockholm", "selex", "vie", "vienna", "txt", "gz",
]


class Options(BaseModel):
    mode: Literal["sequences", "profiles", "add-to-profile"] = Field(default="sequences", title="比对模式")
    sequences: str = Field(default="", title="粘贴序列", multiline=True)
    sequence_file: Optional[InputFilePath] = Field(default=None, title="或上传序列文件", ftypes=SEQUENCE_EXTENSIONS)
    profile_one: str = Field(default="", title="粘贴已有比对 1", multiline=True)
    profile_one_file: Optional[InputFilePath] = Field(default=None, title="或上传已有比对 1", ftypes=SEQUENCE_EXTENSIONS)
    profile_two: str = Field(default="", title="粘贴已有比对 2", multiline=True)
    profile_two_file: Optional[InputFilePath] = Field(default=None, title="或上传已有比对 2", ftypes=SEQUENCE_EXTENSIONS)
    sequence_type: Literal["auto", "protein", "dna", "rna"] = Field(default="auto", title="序列类型")
    output_format: SequenceFormat = Field(default="fasta", title="输出格式")
    iterations: int = Field(default=0, ge=0, le=5, title="迭代精修次数")
    full_matrix: bool = Field(default=False, title="计算完整距离矩阵")
    output_order: Literal["input-order", "tree-order"] = Field(default="input-order", title="输出顺序")
    dealign: bool = Field(default=False, title="去掉待比对序列中的已有缺口")
    output_distances: bool = Field(default=False, title="输出距离矩阵")
    output_tree: bool = Field(default=False, title="输出引导树")
    native_input_format: InputFormat = Field(default="auto", title="显式指定输入格式")
    as_profile: bool = Field(default=False, title="把序列作为已有比对")
    full_iter: bool = Field(default=False, title="迭代中计算完整距离矩阵")
    pileup: bool = Field(default=False, title="按顺序逐条比对")
    kimura: bool = Field(default=False, title="使用 Kimura 距离校正")
    percent_identity: bool = Field(default=False, title="以百分比一致性输出矩阵")
    auto_parameters: bool = Field(default=False, title="由工具自动设置参数")
    residue_numbers: bool = Field(default=False, title="输出残基编号")
    output_clustering: bool = Field(default=False, title="输出聚类诊断")
    output_posterior: bool = Field(default=False, title="输出后验概率")
    cluster_size: int = Field(default=100, ge=2, title="mBed 聚类大小")
    transitivity: int = Field(default=0, ge=0, title="传递性")
    guide_tree_cap: int = Field(default=2147483647, ge=0, le=2147483647, title="引导树迭代上限")
    hmm_cap: int = Field(default=2147483647, ge=-2147483648, le=2147483647, title="隐马尔可夫模型迭代上限")
    wrap: int = Field(default=60, ge=1, le=10000, title="输出行宽")
    distance_file: Optional[InputFilePath] = Field(default=None, title="预计算距离矩阵", ftypes=["txt", "mat"])
    tree_file: Optional[InputFilePath] = Field(default=None, title="预计算引导树", ftypes=["newick", "nwk", "tree", "txt"])
    hmm_file: Optional[InputFilePath] = Field(default=None, title="可选隐马尔可夫模型", ftypes=["hmm", "txt"])
    pseudo_file: Optional[InputFilePath] = Field(default=None, title="可选伪计数参数", ftypes=["txt"])
    output_dir: OutputDirectory = Field(default="./output", title="结果目录")


def main(options: Options) -> int:
    align(options, Path(options.output_dir.get_full_path()))
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
