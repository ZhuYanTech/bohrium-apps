# 多量表蛋白质疏水性曲线

在既有蛋白质序列上绘制局部疏水性或亲水性。每个点表示一个完整窗口内适用残基的平均值。应用提供 17 种量表，默认采用 Eisenberg 一致性量表，支持按序列导出图形和数据。

| 输入 | 输出 |
| --- | --- |
| 蛋白质文本、序列文件、PDB 文件或 RCSB PDB 编号 | 疏水性曲线、窗中心数据、统计摘要和所选量表 |

量表和结构读取使用 Biopython。绘图使用 Matplotlib。[Biopython](https://github.com/biopython/biopython) · [Matplotlib](https://github.com/matplotlib/matplotlib)
