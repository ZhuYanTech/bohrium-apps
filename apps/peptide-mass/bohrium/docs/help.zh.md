# 酶切肽段质量计算使用手册

按所选断裂规则切分输入序列并计算肽段质量或质荷比。漏切允许跨过一定数量的理论位点。

## 输入

上传 FASTA 或 TXT、粘贴一条蛋白质序列，或按四位 PDB 编号获取 FASTA。多条序列使用文件。质量计算要求标准氨基酸。

## 设置

| 设置 | 默认值 | 作用 |
| --- | --- | --- |
| 切分规则 | `trypsin` | 可用 `trypsin_all`、`lys_c`、`arg_c`、`asp_n`、`glu_c_phosphate`、`glu_c_bicarbonate`、`chymotrypsin`、`pepsin`、`proteinase_k`、`cnbr`、`formic_acid`。 |
| 漏切位点数 | 0 | 允许 0–5。 |
| 质量与离子 | `mono`，`h` | 质量可选 `mono`、`average`。离子可选 `h`、`neutral`、`minus_h`、`2h`、`3h`。 |
| 残基修饰 | 无 | 半胱氨酸可用 `none`、`cam`、`cm`、`vp`、`acrylamide`。甲硫氨酸氧化默认关闭。 |
| 质量范围与排序 | 不限，`position` | 可设质量或 m/z 上下限。排序可选 `position` 或 `mass`。 |

## 结果文件

`peptides.csv` 记录蛋白质标识、肽段首尾位置、序列、长度、质量或 m/z 及漏切数。位置从 1 开始，质量保留四位小数。

## 示例

输入 `AKR`，按默认胰蛋白酶和单质子离子计算，得到 `AK` 的 218.1499 和 `R` 的 175.1190。

## 结果解读与限制

切分结果来自序列规则。实际酶切也受实验条件与可及性影响。比较多电荷离子时应核对质子数和电荷数。
