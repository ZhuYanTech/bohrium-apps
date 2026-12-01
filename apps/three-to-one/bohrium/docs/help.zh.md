# 氨基酸三字母转单字母使用手册

把氨基酸三字母代码转换成单字母序列。

## 输入

粘贴一行三字母代码或上传 TXT、FASTA、SEQ 文件。多条使用文件。Word 或 PDF 需先提取纯文本。

## 设置

| 设置 | 默认值 | 作用 |
| --- | --- | --- |
| 输入分隔符 | `auto` | 可用 `hyphen`、`space`、`comma`、`tab`、`semicolon`、`custom`。自定义分隔符默认 `/`。 |
| 未知代码 | `x` | 可换为 X、跳过 `skip`、报错 `error` 或在括号中保留 `bracket`。 |
| 大小写、标题和换行 | 大写，保留标题，0 | 可切换小写、关闭标题保留或设置每行字符数。0 不换行。 |

## 结果文件

下载 `converted.txt`。`run.log` 记录未知代码的计数。

## 示例

`Cys-Tyr-Ile-Gln-Asn-Cys-Pro-Leu-Gly` 得到 `CYIQNCPLG`。选择自定义 `/` 和 `bracket`，`Ala/unknown/Arg` 得到 `A[unknown]R`。

## 结果解读与限制

转换的单位是氨基酸代码，结果不表示翻译核酸或还原蛋白质修饰。留意未知代码策略。
