import sys
from pathlib import Path
from typing import Literal, Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import infer_tree


class Options(BaseModel):
    alignment: Optional[InputFilePath] = Field(
        default=None, title="上传比对文件",
        ftypes=["fa", "fas", "fasta", "phy", "phylip", "nex", "nexus", "aln", "clustal", "msf", "counts", "gz"],
    )
    alignment_text: str = Field(default="", title="或粘贴比对文本", multiline=True)
    sequence_type: Literal["auto", "DNA", "AA", "CODON", "BIN", "MORPH", "NT2AA"] = Field(
        default="auto", title="序列类型",
    )
    model: str = Field(default="MFP", title="替换模型或 ModelFinder 模式")
    bootstrap: int = Field(default=0, ge=0, le=10000, title="超快速自举次数")
    sh_alrt: int = Field(default=0, ge=0, le=10000, title="SH-aLRT 次数")
    seed: Optional[int] = Field(default=None, ge=1, le=2147483647, title="随机种子")
    output_dir: OutputDirectory = Field(default="./output", title="输出目录")


def main(options: Options) -> int:
    source = Path(options.alignment.get_full_path()) if options.alignment else None
    infer_tree(options, source, Path(options.output_dir.get_full_path()))
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
