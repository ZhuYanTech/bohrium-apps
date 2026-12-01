# ProteinIQ 历史热度前 20 转换清单

以 2026-12-01 归档的工具覆盖表 `historical_rank` 为排序依据，沿用归档中的历史名次。每个 App 独立构建专属镜像。玻尔开发者页面的来源只填写开源 GitHub 仓库。

| 历史排名 | 来源工具 | 我方代码 / 玻尔 App | 状态或待核对项 |
| ---: | --- | --- | --- |
| 1 | [Open Babel](https://proteiniq.io/app/open-babel) | [代码](open-babel/) · [广场](https://www.bohrium.com/apps/open-babel) | 此前发布已核验，本轮复查 1.0.0 已发布、App 已上线。兼容差异见既有验收。 |
| 2 | [PDBFixer](https://proteiniq.io/app/pdb-fixer) | — | 结构修复可单独评估。完整同构包括定点改造输入，和结构整理分开验收。 |
| 3 | [Ramachandran plot](https://proteiniq.io/app/ramachandran-plot) | [代码](ramachandran-plot/) · [广场](https://www.bohrium.com/apps/ramachandran-plot) | 此前发布已核验，本轮复查 1.0.0 已发布、App 已上线。兼容差异见既有验收。 |
| 4 | [Protein to DNA converter](https://proteiniq.io/app/protein-to-dna) | — | 包含面向宿主的序列优化和合成准备，暂停该转换。 |
| 5 | [PROPKA 3](https://proteiniq.io/app/propka) | [代码](propka/) · [广场](https://www.bohrium.com/apps/propka) | 本轮已发布并复查上线，详见下方验收。 |
| 6 | [MolProbity](https://proteiniq.io/app/molprobity) | — | 核对上游版本、可再分发依赖及原生结构质量统计。 |
| 7 | [Boltz-2](https://proteiniq.io/app/boltz-2) | [既有代码](boltz2/) | 仓库已有 boltz2。玻尔版本页未能确认我方管理记录，GPU 镜像与发布仍未核实。 |
| 8 | [Hydropathy plot](https://proteiniq.io/app/hydropathy-plot) | [代码](hydropathy-plot/) · [广场](https://www.bohrium.com/apps/hydropathy-plot) | 此前发布已核验，本轮复查 1.0.0 已发布、App 已上线。兼容差异见既有验收。 |
| 9 | [SASA calculator](https://proteiniq.io/app/sasa-calculator) | [代码](sasa-calculator/) · [广场](https://www.bohrium.com/apps/sasa-calculator) | 此前发布已核验，本轮复查 1.0.0 已发布、App 已上线。兼容差异见既有验收。 |
| 10 | [DSSP](https://proteiniq.io/app/dssp) | — | 以原生 DSSP 的 mmCIF 结果为基准，核对残基映射和各输出格式。 |
| 11 | [ESMFold](https://proteiniq.io/app/esmfold) | — | 先查已有开发者 App、上游模型许可及权重、GPU 路径。 |
| 12 | [AlphaFold2](https://proteiniq.io/app/alphafold-2) | — | 来源链接为 ColabFold。先分清来源版本、参数和权重许可。 |
| 13 | [Chou-Fasman](https://proteiniq.io/app/chou-fasman) | — | 先比对来源的倾向值、延伸规则和重叠区处理。 |
| 14 | [PeptideBuilder](https://proteiniq.io/app/peptidebuilder) | — | 复核结构输入、坐标参数及输出格式。 |
| 15 | [SDF to PDB Converter](https://proteiniq.io/app/sdf-to-pdb) | — | 验证记录拆分、自动或指定原子类型及链标识。 |
| 16 | [Hydrophobicity plot](https://proteiniq.io/app/hydrophobicity-plot) | — | 与第 8 名区分，分别核对比例尺、窗口和输出。 |
| 17 | [PDB to FASTA converter](https://proteiniq.io/app/pdb-to-fasta) | [代码](pdb-to-fasta/) · [广场](https://www.bohrium.com/apps/pdb-to-fasta) | 此前发布已核验，本轮复查 1.0.0 已发布、App 已上线。兼容差异见既有验收。 |
| 18 | [IQ-TREE](https://proteiniq.io/app/iq-tree) | — | 核对原生版本、模型选项、树结果和随机性。 |
| 19 | [RNAfold](https://proteiniq.io/app/rnafold) | — | 核对序列批量、可选结构限制及结构/能量产物。 |
| 20 | [Aggrescan3D](https://proteiniq.io/app/aggrescan3d) | — | 当前来源链接是 Bitbucket，须核对可接受的开源 GitHub 来源及版本。 |

既有应用的历史版本、上架和兼容差异见[此前批量验收](BATCH-10-VERIFICATION.md)。

## 首个样板 · 第 5 名 PROPKA 3

2026-12-01 复核完成。选择 PROPKA 是因为来源明确标注 3.5.1，上游版本、原生输出和公开样例可固定，可用零价 CPU 验证云端计算。它还覆盖文件上传、编号查询、布尔开关、数值范围和双语文档，可检验后续批次的主要步骤。

| 状态 | 证据 |
| --- | --- |
| GitHub 源码 | [1d9e19b](https://github.com/ZhuYanTech/bohrium-apps/commit/1d9e19b7a340db12c834a68a360c340ef6b30d6d)，源代码、固定依赖、许可证、双语文档及回归样例 |
| 专属镜像 | [zhuyan-xlab/propka:1.0.0](https://www.bohrium.com/developer/image-detail/zhuyan-xlab/propka?tab=versions)，linux/amd64，开发者镜像可用 |
| 镜像摘要 | `sha256:ce577d69fbd1f79da3e90db4ec7bdf98fc54e1af0166339b0537b954578126e4` |
| 应用版本 | [1.0.0 已发布](https://www.bohrium.com/developer/detail/propka?tab=versions)，绑定同一专属项目镜像、`/app/launching.py` 和 `/usr/local/bin/python3` |
| 网页表单 | [测试版 502473](https://www.bohrium.com/apps/propka/job?type=app&deploymentId=502473&mode=debug)，13 个可见字段、上传扩展名和默认值已核对 |
| 云端计算 | 文件样例任务 `6c1e872eb9ad49c89209de938164f94c`，PDB 编号任务 `a4706c436ca24b39b51a70b6bcca964a`。两项退出码 0，提交时 c1_m2_cpu 单价为 0.00 元/小时 |
| 双语内容 | 镜像和 App 的简述、三个标签及八份 Markdown 已保存并回读。开发者文档来源为开源 [jensengroup/propka](https://github.com/jensengroup/propka) |
| 公开上架 | [App 详情](https://www.bohrium.com/apps/propka)可访问，App 广场检索返回同一应用标识 `propka` |

### 输入与计算对齐

| 来源端行为 | 玻尔对应项及验证 |
| --- | --- |
| 一份 PDB、ENT 或 CIF 结构，或 RCSB PDB 编号 | 同一来源弹窗拆成文件和四位 PDB 编号两个字段。后端验证二选一。另接受 `.mmcif` 扩展名，CIF 经 PDB 转换保留可表示的编号，对超宽标识报错。 |
| 链和可滴定位点筛选 | 链和位点用单行列表。通过 A 链、位点 A:16、未知链警告、未知位点警告及全无有效链拒绝测试。 |
| 显示耦合残基、保留输入质子 | 两项默认关闭，对应原生开关。容器验证开启后生成替代状态报告。 |
| 目标 pH、折叠曲线显示窗口、稳定性计算网格 | 默认 7.0、0–14 步长 1、0–14 步长 0.1。窗口和网格分别展开为 3 个数值输入，运行时验证上下限和步长。网页按两位小数显示，按数值比对。 |
| 结果表、原生报告和日志 | 与帮助列定义一致。网页以任务产物下载文件。 |

来源行为依据公开表单与帮助，上游数值基准通过独立原生命令调用获得。来源服务的运行结果需登录并使用积分，本次未提交来源任务。来源界面和帮助显示的文件上限分别为 1 MB 和 50 MB。实现允许单份文件至 50 MiB，玻尔实际上传限制另计。来源独立批量界面和原位结果展示仍有差异。

### 可重现结果

公开泛素结构 1UBQ 默认生成 26 条位点记录。A 链 ASP 21 的预测 pKa 为 3.36，模型 pKa 为 3.80，偏移为 −0.44。源代码的测试用同一输入比较 PDB、ENT 和 mmCIF，并验证冲突输入、链选择和网格顺序等失败分支。

两份云端任务下载的 `propka-results.csv` 均与本地逐字一致，SHA-256 为 `64e52ca69d4b4c5b00abe547e3ae3fb77590c3a3bef12350efc3ed162439109e`。原生 `1UBQ.pka` 与上游 3.5.1 命令行输出逐字一致，SHA-256 为 `320d0a2fb9716c770d35c9884dcd65b157e8e047d1b96137036e40930b9d896b`。网页测试页推荐机型显示 0.16 元/小时，实际计算使用 App 的同一镜像和入口，在零价批处理完成。

### 流程复盘

1. 以历史排名表固定范围，先查仓库和开发者页。已有的 5 个上线应用继续用其独立镜像，新增样板占 1 条项目镜像记录。
2. 先固定工具版本和来源字段，再生成 Launching 声明。同一个来源输入组可映射到两个控件，需增加运行时互斥校验。默认值以控件类型规范化后对照，避免把 `7` 与 `7.00` 误报为差异。
3. 按项目镜像已上传、开发者镜像同步完成、应用测试版可用三步记录。首次检查时镜像版本显示同步中，后续确认可用再核对测试表单。
4. 文档编辑器遇到白屏时，重新打开目标栏目，确认当前选中的语言后进入编辑。保存后按语言逐份回读存储正文并核对来源链接。
5. 公开发布分别核对版本与应用状态。首次提交后版本已发布，应用仍未上线，且平台无在审记录。使用页面仍提供的发布入口完成应用级上架，再查公开详情与广场。
