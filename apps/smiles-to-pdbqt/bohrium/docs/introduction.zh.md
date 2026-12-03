# SMILES 转 PDBQT

为已有小分子 SMILES 生成三维构象，并通过 Meeko 导出 PDBQT。

RDKit 首先生成三维坐标和氢原子，Meeko 将坐标、类型和电荷写入 PDBQT。

[开源实现](https://github.com/forlilab/Meeko)
