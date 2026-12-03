import sys
from pathlib import Path
from typing import Literal, Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import run


class Options(BaseModel):
    alignment: InputFilePath = Field(ftypes=["fasta","fa","fas","phy","phylip","aln","txt"],title="已完成的序列比对")
    mode: Literal["search","all","check","evaluate"] = Field(default="search",title="分析模式")
    data: Literal["auto","dna","protein","binary"] = Field(default="auto",title="数据类型")
    model: str = Field(default="",title="模型（留空采用基线）")
    replicates: int = Field(default=100,ge=10,le=1000,title="自举重复次数")
    seed: int = Field(default=42,ge=1,le=2147483647,title="随机种子")
    input_tree: Optional[InputFilePath] = Field(default=None,ftypes=["nwk","tree","tre","txt"],title="评估模式输入树")
    output_dir: OutputDirectory = Field(default="./output", title="结果目录")


def main(options: Options) -> int:
    run(options, Path(options.output_dir.get_full_path()))
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
