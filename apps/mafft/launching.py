import sys
from pathlib import Path
from typing import Literal, Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import run


class Options(BaseModel):
    fasta_text: str = Field(default="",multiline=True,title="FASTA 文本")
    fasta_file: Optional[InputFilePath] = Field(default=None, ftypes=["fasta","fa","fas","fna","faa","txt"],title="或上传 FASTA")
    method: Literal["auto","fft-ns-2","g-ins-i","l-ins-i","e-ins-i"] = Field(default="auto",title="比对算法")
    sequence_type: Literal["auto","protein","nucleotide"] = Field(default="auto",title="序列类型")
    format: Literal["fasta","clustal"] = Field(default="fasta",title="比对输出格式")
    order: Literal["input","aligned"] = Field(default="input",title="输出顺序")
    reverse: Literal["off","fast","accurate"] = Field(default="off",title="核酸方向调整")
    output_dir: OutputDirectory = Field(default="./output", title="结果目录")


def main(options: Options) -> int:
    run(options, Path(options.output_dir.get_full_path()))
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
