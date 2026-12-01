# SMILES 转 PDB

将小分子的 SMILES 表达式转换为三维 PDB 坐标。可批量处理，默认生成显式氢坐标并使用通用力场（UFF）改善初始几何构型。每个分子单独输出到自己的 PDB 文件。

开源实现 [RDKit](https://github.com/rdkit/rdkit)
