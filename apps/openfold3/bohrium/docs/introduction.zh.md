# OpenFold3 结构预测

OpenFold3 通过扩散模型生成生物分子复合物的三维结构，并为每个样本计算结构置信度。本应用使用 OpenFold3 0.5.0 和 OpenBind-0。每个任务包含一条蛋白链，可选一条配体、DNA 链和 RNA 链。

输出包括按模型分数排序的预测样本、排名第一的 CIF 或 PDB 结构，以及逐样本置信度表。可用局部置信度定位需要复核的区域，并用整体及界面分数判断预测结构的可信程度。

来源为 Apache 2.0 开源项目。[OpenFold3 GitHub](https://github.com/aqlaboratory/openfold-3)
