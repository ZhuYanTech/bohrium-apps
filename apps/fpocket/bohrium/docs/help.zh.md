# Fpocket 几何口袋分析使用手册

## 输入与选项

- 上传现有 PDB、ENT 或 mmCIF 结构，可用 gzip 压缩。按上游自动方式扫描几何空腔。
- 默认最小与最大 Alpha 球半径分别为 3.4 Å 和 6.2 Å，每个口袋至少 15 个 Alpha 球。

## 结果与说明

pockets 目录包含上游生成的口袋坐标与信息文件。fpocket.log 保存原生日志，summary.json 记录识别出的口袋文件数。本版提供自动扫描。
