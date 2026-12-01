import sys
from pathlib import Path
from typing import Literal, Optional

from dp.launching.cli import default_minimal_exception_handler, to_runner
from dp.launching.typing import BaseModel, Field, InputFilePath, OutputDirectory

from tool import convert


class Options(BaseModel):
    sequence_file: Optional[InputFilePath] = Field(
        default=None, title="序列文件",
        ftypes=["gb", "gbk", "gbff", "embl", "fastq", "fq", "aln", "sto", "phy", "phylip",
                "nex", "nexus", "msf", "pdb", "ent", "cif", "mmcif", "csv", "tsv",
                "fa", "fasta", "fas", "fna", "faa", "txt"],
    )
    sequence_text: str = Field(default="", title="或粘贴序列文件正文", multiline=True)
    sequence_type: Literal["auto", "dna", "rna", "nucleotide", "protein"] = Field(
        default="auto", title="序列类型"
    )
    names: Literal["input", "numbered"] = Field(default="input", title="序列命名方式")
    prefix: str = Field(default="seq", title="编号前缀")
    wrap: Literal["80", "60", "0", "custom"] = Field(default="80", title="换行（0 为单行）")
    custom_width: int = Field(default=80, ge=0, le=10000, title="自定义每行字符数")
    preserve_gaps: bool = Field(default=False, title="保留比对缺口")
    preserve_stops: bool = Field(default=False, title="保留末尾终止标记")
    letter_case: Literal["upper", "lower", "original"] = Field(default="upper", title="字母大小写")
    validation: Literal["lenient", "strict", "off"] = Field(default="lenient", title="字符校验")
    keep_descriptions: bool = Field(default=False, title="编号时保留原说明")
    output_dir: OutputDirectory = Field(default="./output", title="结果目录")


def main(options: Options) -> int:
    source = Path(options.sequence_file.get_full_path()) if options.sequence_file else None
    convert(options, source, Path(options.output_dir.get_full_path()))
    return 0


if __name__ == "__main__":
    to_runner(Options, main, version="1.0.0", exception_handler=default_minimal_exception_handler)(sys.argv[1:])
