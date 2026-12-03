# SMILES 转 MOL2使用手册

## 输入与选项

- 粘贴每行一条 SMILES，或上传 SMI、SMILES、TXT、CSV 或 TSV。表格可用 smiles 列和 name 列。每批最多 10 条。
- 默认添加氢原子并做几何处理。关闭几何优化时使用较快的坐标生成模式。

## 结果与说明

每个成功条目输出一个 MOL2，conversion.csv 报告逐条状态和文件名。生成的坐标是一种候选构象。
