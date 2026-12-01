# 多量表疏水性曲线使用手册

## 输入

三选一。粘贴纯蛋白质序列或 FASTA 文本，上传 `.txt`、`.fasta`、`.fa`、`.fas` 或 `.pdb` 文件，或填入一个四位 RCSB PDB 编号。用 FASTA 标题分隔多条序列。PDB 文件取第一模型，逐条蛋白质链处理。

## 设置

| 参数 | 默认值 | 说明 |
| --- | --- | --- |
| 滑动窗口 | 9 | 取 5 至 21 的奇数。位置从 1 开始，标在完整窗口中心。短于窗口的记录跳过。 |
| 量表 | Eisenberg | 可选 Sweet、Fauchere、AbrahamLeo、Roseman、Janin、Rose、Miyazawa、BlackMould、Aboderin、Wilson、Cowan3.4、Cowan7.5、HoppWoods、Parker、BullBreese、Guy。 |

移除空白、序列行的数字、缺口和终止符。B 取 D 与 N 的均值，Z 取 E 与 Q 的均值，X 取二十种标准氨基酸的均值。含 U、O 或 J 的窗口仅对可赋值残基求平均。

## 输出

- `profile_*.png` 为逐条曲线，`profile.csv` 含位置、中心残基、均值和参与求平均的残基数。
- `summary.csv` 记录范围、均值、基线和取值方向。`scale.csv` 提供所用量表值，`run.json` 列出跳过或清理信息。
- 量表跨正负时参考线为零，其余使用二十种氨基酸的平均值。HoppWoods、Parker、BullBreese 和 Guy 的高值表示更亲水。量表单位和方向各异，比较序列时保持同一量表和窗口。
