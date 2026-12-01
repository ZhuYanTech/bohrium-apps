# SMILES 转 SDF

将小分子的 SMILES 表达式转换为三维 SDF 坐标。可批量处理，默认生成显式氢坐标并使用通用力场（UFF）改善初始几何构型。多个分子成功转换时，也会提供合并后的 SDF 文件。

开源实现 [RDKit](https://github.com/rdkit/rdkit)
