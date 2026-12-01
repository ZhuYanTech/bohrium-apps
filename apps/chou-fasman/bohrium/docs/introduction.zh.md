# Chou-Fasman 蛋白质二级结构预测

使用 Chou-Fasman 构象倾向规则，从已有氨基酸序列为每个残基估计螺旋（H）、折叠片（E）、转角（T）或无规则卷曲（C）。算法依次检查螺旋和折叠片成核、延伸及重叠，再评估四肽转角。结果适合演示邻近残基如何共同影响经验规则。

| 输入 | 输出 |
| --- | --- |
| 蛋白质文本、FASTA 文件或 RCSB PDB 编号 | 结构字符、状态比例、连续片段摘要与逐残基倾向 |

实现以公开的 Chou-Fasman 规则和构象倾向参数为依据。上游为本仓库的 MIT 许可实现。[开源实现](https://github.com/ZhuYanTech/bohrium-apps/tree/main/apps/chou-fasman)
