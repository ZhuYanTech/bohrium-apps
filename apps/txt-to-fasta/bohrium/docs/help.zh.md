# 文本转 FASTA 使用手册

将含序列、编号或标题的文本整理成 FASTA。每条记录由一行以 `>` 开头的标题和后续序列组成。

## 输入

粘贴一行文本或上传 TXT、FASTA、SEQ、CSV、TSV。多段或多行通过文件上传。表格要求 `sequence` 或 `seq` 列，可另加 `name` 或 `id`。Word 或 PDF 先提取纯文本。

## 设置

| 设置 | 默认值 | 作用 |
| --- | --- | --- |
| 记录分组 | `auto` | 可选空行 `blank`、合并 `join` 或自定义 `custom`。自定义需要填写分隔符。 |
| 序列类型 | `auto` | 可设 `dna`、`rna`、`nucleotide`、`protein`。 |
| 命名、换行与大小写 | `input`，0，`upper` | 可用 `numbered` 编号，设置字符宽度，或选 `lower`、`original`。0 不换行。 |
| 校验与缺口、终止符 | `lenient`，两项关闭 | 校验可用 `strict`、`off`。按需要保留缺口与终止符。 |

## 结果文件

下载 `sequences.fasta` 及 `run.log`。日志记录略过的条目和原因。

## 示例

输入 `1 mkt ayia` 得到 `MKTAYIA`。若无标题的序列被拆开，可用 `join` 合并后再检查产物。

## 结果解读与限制

文件扩展名只是名称。校验时检查 FASTA 标题、序列记录数和日志。字母过滤与分组设置会改变最终内容。
