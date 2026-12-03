# SDF 转 PDBQT使用手册

## 输入与选项

- 上传一份带有三维坐标的 SDF。支持最多 10 条记录及每条最多 300 个重原子。
- 可选 JSON 参数为 flexible_amides、rigid_macrocycles、hydrate，取布尔值，默认为 Meeko 自带设置。

## 结果与说明

每个成功条目输出一个或多个 PDBQT 文件，conversion.csv 保存逐条结果。缺少三维坐标或无法解析的记录会报错。
