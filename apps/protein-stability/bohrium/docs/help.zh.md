# 使用手册

## 提供蛋白质序列

粘贴一条原始蛋白质序列或一条、多条 FASTA 记录，或上传 UTF-8 `.txt`、`.fasta`、`.fa` 或 `.fas` 文件。原始序列可折行，记录名为 `Sequence_1`。FASTA 的每条记录必须在 `>` 后填写名称，输出顺序与输入一致。仅接受 20 种标准氨基酸的单字母代码，支持大小写。每条序列至少含两个残基。

估算净电荷所用的 pH 范围为 0 至 14，默认 7.0。pH 只改变净电荷估计值。

## 读取结果

下载 `stability.csv` 获取完整精度的结果，下载 `run.json` 查询 Biopython 版本、序列计数及所用 pH。

| 列 | 含义 |
| --- | --- |
| `sequence_id` | FASTA 标题，或原始序列的分配名称 |
| `sequence_length` | 氨基酸残基数 |
| `instability_index` | 基于相邻残基对的 Guruprasad 不稳定指数 |
| `instability_classification` | 按指数分类，低于 40 为 `Stable`，其余为 `Unstable` |
| `aliphatic_index` | 丙氨酸、缬氨酸、异亮氨酸及亮氨酸的相对侧链体积贡献，计算式为 100 × (A + 2.9V + 3.9[I + L]) / 序列长度 |
| `gravy` | 全序列残基 Kyte–Doolittle 疏水性值的平均值 |
| `aromaticity` | 苯丙氨酸、色氨酸和酪氨酸残基的总占比 |
| `estimated_net_charge` | 采用 Bjellqvist 的末端和可解离侧链酸度常数，通过亨德森–哈塞尔巴尔赫方程估算的净电荷 |
| `charge_ph` | 估算净电荷时采用的 pH |
| `charged_residue_fraction` | K、R、H、D 和 E 残基的总占比 |

各项序列指标反映独立的性质。折叠、熔解温度、储存寿命和折叠状态下的电荷需要结构或实验数据判断。可解离基团所处环境会影响净电荷。全序列平均疏水性会平滑局部变化。
