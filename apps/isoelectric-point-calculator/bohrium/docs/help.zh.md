# 蛋白质与多肽等电点计算使用手册

## 输入与选项

- 粘贴蛋白质文本或多条 FASTA，也可上传一个序列文件。支持 20 种标准氨基酸。
- 默认使用 Biopython 的 Bjellqvist 标度，可选 EMBOSS 的固定 pKa 标度。

## 结果与说明

isoelectric_points.csv 报告标度、理论 pI 和 pH 7 时的预测净电荷。本版包含两类序列 pKa 模型。
