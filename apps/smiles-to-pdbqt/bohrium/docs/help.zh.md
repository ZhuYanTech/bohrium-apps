# SMILES 转 PDBQT使用手册

## 输入与选项

- 每行输入一条 SMILES，可在其后添加名称。可粘贴文本或上传 SMI、SMILES 或 TXT 文件，每批最多 10 条。
- 可选 JSON 参数为 flexible_amides、rigid_macrocycles、hydrate，取布尔值，默认为 Meeko 自带设置。

## 结果与说明

每个成功条目输出一个或多个 PDBQT 文件。conversion.csv 记录转换结果，初始构象需按后续用途自行核对。
