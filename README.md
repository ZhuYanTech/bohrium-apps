# Bohrium Apps — ZhuYanTech

[English below](#english)

本仓库收录 ZhuYanTech 的玻尔（Bohrium）应用源码。每个应用的发布状态见下表。
**不再按应用各建一个库**：新应用就是 `apps/` 下的一个新目录。

> 原则（不变）：玻尔有自己的计算引擎。我们只做应用、发布镜像；
> 用户在玻尔上自己开节点、用玻尔算力跑，算力费由用户付给玻尔。
> 应用计算在玻尔完成。支持 PDB 编号的应用可按编号读取公开结构数据。仓库不含密钥。

仓库：https://github.com/ZhuYanTech/bohrium-apps

## 已上架应用

[本批发布验收 · 2026-12-03](RELEASE-2026-12-03.md)

[本批发布验收清单](RELEASE-2026-12-01.md)

2026-12-01 核对了 App 广场、公开详情页及发布版本。每项链接到对应源码。

| 玻尔 App | 已发布版本 | 源码目录 |
| --- | --- | --- |
| [Fpocket 几何口袋分析](https://www.bohrium.com/apps/fpocket) | 1.0.0 | [apps/fpocket/](apps/fpocket/) |
| [US-align 通用结构比对](https://www.bohrium.com/apps/usalign) | 1.0.0 | [apps/usalign/](apps/usalign/) |
| [DockQ 结构对接质量评分](https://www.bohrium.com/apps/dockq) | 1.0.0 | [apps/dockq/](apps/dockq/) |
| [RAxML-NG 系统发育树](https://www.bohrium.com/apps/raxml-ng) | 1.0.0 | [apps/raxml-ng/](apps/raxml-ng/) |
| [PDB 转 MOL2](https://www.bohrium.com/apps/pdb-to-mol2) | 1.0.0 | [apps/pdb-to-mol2/](apps/pdb-to-mol2/) |
| [PDB 转 SDF](https://www.bohrium.com/apps/pdb-to-sdf) | 1.0.0 | [apps/pdb-to-sdf/](apps/pdb-to-sdf/) |
| [蛋白质与多肽等电点计算](https://www.bohrium.com/apps/isoelectric-point-calculator) | 1.0.0 | [apps/isoelectric-point-calculator/](apps/isoelectric-point-calculator/) |
| [SMILES 转 PDBQT](https://www.bohrium.com/apps/smiles-to-pdbqt) | 1.0.0 | [apps/smiles-to-pdbqt/](apps/smiles-to-pdbqt/) |
| [MAFFT 多序列比对](https://www.bohrium.com/apps/mafft) | 1.0.0 | [apps/mafft/](apps/mafft/) |
| [SDF 转 PDBQT](https://www.bohrium.com/apps/sdf-to-pdbqt) | 1.0.0 | [apps/sdf-to-pdbqt/](apps/sdf-to-pdbqt/) |
| [蛋白质理论切割位点](https://www.bohrium.com/apps/peptide-cutter) | 1.0.0 | [apps/peptide-cutter/](apps/peptide-cutter/) |
| [SMILES 转 MOL2](https://www.bohrium.com/apps/smiles-to-mol2) | 1.0.0 | [apps/smiles-to-mol2/](apps/smiles-to-mol2/) |
| [SDF 转 SMILES](https://www.bohrium.com/apps/sdf-to-smiles) | 1.0.0 | [apps/sdf-to-smiles/](apps/sdf-to-smiles/) |
| [蛋白质理化参数](https://www.bohrium.com/apps/protein-parameters) | 1.0.0 | [apps/protein-parameters/](apps/protein-parameters/) |
| [PDB 实验结构下载](https://www.bohrium.com/apps/pdb-download) | 1.0.0 | [apps/pdb-download/](apps/pdb-download/) |
| [RNA 转 DNA 记号](https://www.bohrium.com/apps/rna-to-dna) | 1.0.0 | [apps/rna-to-dna/](apps/rna-to-dna/) |
| [CSV 转 FASTA](https://www.bohrium.com/apps/csv-to-fasta) | 1.0.0 | [apps/csv-to-fasta/](apps/csv-to-fasta/) |
| [开放阅读框查找](https://www.bohrium.com/apps/orf-finder) | 1.0.0 | [apps/orf-finder/](apps/orf-finder/) |
| [FASTA 转 FASTQ](https://www.bohrium.com/apps/fasta-to-fastq) | 1.0.0 | [apps/fasta-to-fastq/](apps/fasta-to-fastq/) |
| [氨基酸组成统计](https://www.bohrium.com/apps/amino-acid-composition) | 1.0.0 | [apps/amino-acid-composition/](apps/amino-acid-composition/) |
| [DSSP 蛋白质二级结构注释](https://www.bohrium.com/apps/dssp) | 1.0.0 | [apps/dssp/](apps/dssp/) |
| [分子动力学轨迹分析](https://www.bohrium.com/apps/md-trajectory-analysis) | 1.0.0 | [apps/md-trajectory-analysis/](apps/md-trajectory-analysis/) |
| [PeptideBuilder 理想化肽链构象](https://www.bohrium.com/apps/peptidebuilder) | 1.0.0 | [apps/peptidebuilder/](apps/peptidebuilder/) |
| [多格式转 FASTA](https://www.bohrium.com/apps/fasta-converter) | 1.0.0 | [apps/fasta-converter/](apps/fasta-converter/) |
| [MOL2 转 SMILES](https://www.bohrium.com/apps/mol2-to-smiles) | 1.0.0 | [apps/mol2-to-smiles/](apps/mol2-to-smiles/) |
| [PDBFixer 结构修复](https://www.bohrium.com/apps/pdb-fixer) | 1.0.0 | [apps/pdb-fixer/](apps/pdb-fixer/) |
| [IQ-TREE 最大似然系统发育树](https://www.bohrium.com/apps/iq-tree) | 1.0.0 | [apps/iq-tree/](apps/iq-tree/) |
| [PDB2PQR 静电参数化](https://www.bohrium.com/apps/pdb2pqr) | 1.0.0 | [apps/pdb2pqr/](apps/pdb2pqr/) |
| [多量表蛋白质疏水性曲线](https://www.bohrium.com/apps/hydrophobicity-plot) | 1.0.0 | [apps/hydrophobicity-plot/](apps/hydrophobicity-plot/) |
| [DNA 序列翻译为蛋白质](https://www.bohrium.com/apps/dna-to-protein) | 1.0.0 | [apps/dna-to-protein/](apps/dna-to-protein/) |
| [蛋白质序列稳定性指标](https://www.bohrium.com/apps/protein-stability) | 1.0.0 | [apps/protein-stability/](apps/protein-stability/) |
| [Clustal Omega 多序列比对](https://www.bohrium.com/apps/clustal-omega) | 1.0.0 | [apps/clustal-omega/](apps/clustal-omega/) |
| [SMILES 转 PDB](https://www.bohrium.com/apps/smiles-to-pdb) | 1.0.0 | [apps/smiles-to-pdb/](apps/smiles-to-pdb/) |
| [SMILES 转 SDF](https://www.bohrium.com/apps/smiles-to-sdf) | 1.0.0 | [apps/smiles-to-sdf/](apps/smiles-to-sdf/) |
| [分子描述符](https://www.bohrium.com/apps/molecular-descriptors) | 1.0.0 | [apps/molecular-descriptors/](apps/molecular-descriptors/) |
| [蛋白质净电荷曲线](https://www.bohrium.com/apps/charge-plot) | 1.0.0 | [apps/charge-plot/](apps/charge-plot/) |
| [Chou-Fasman 蛋白质二级结构预测](https://www.bohrium.com/apps/chou-fasman) | 1.0.0 | [apps/chou-fasman/](apps/chou-fasman/) |
| [SDF 转 PDB](https://www.bohrium.com/apps/sdf-to-pdb) | 1.0.0 | [apps/sdf-to-pdb/](apps/sdf-to-pdb/) |
| [DNA 序列转 RNA 格式](https://www.bohrium.com/apps/dna-to-rna) | 1.0.0 | [apps/dna-to-rna/](apps/dna-to-rna/) |
| [FASTA 文件拆分](https://www.bohrium.com/apps/fasta-splitter) | 1.0.0 | [apps/fasta-splitter/](apps/fasta-splitter/) |
| [Boltz-2 共折叠与亲和力预测](https://www.bohrium.com/apps/boltz2-cofolding-affinity) | 1.0.0 | [`apps/boltz2/`](apps/boltz2/) |
| [蛋白质亲疏水性曲线](https://www.bohrium.com/apps/hydropathy-plot) | 1.0.0 | [`apps/hydropathy-plot/`](apps/hydropathy-plot/) |
| [Lipinski 五规则](https://www.bohrium.com/apps/lipinskis-rule-of-5) | 1.0.0 | [`apps/lipinskis-rule-of-5/`](apps/lipinskis-rule-of-5/) |
| [Open Babel 分子格式转换](https://www.bohrium.com/apps/open-babel) | 1.0.0 | [`apps/open-babel/`](apps/open-babel/) |
| [OpenFold3 结构预测](https://www.bohrium.com/apps/openfold3-structure-prediction) | 1.0.0 | [`apps/openfold3/`](apps/openfold3/) |
| [PDB 转 FASTA](https://www.bohrium.com/apps/pdb-to-fasta) | 1.0.0 | [`apps/pdb-to-fasta/`](apps/pdb-to-fasta/) |
| [酶切肽段质量计算](https://www.bohrium.com/apps/peptide-mass) | 1.0.0 | [`apps/peptide-mass/`](apps/peptide-mass/) |
| [PLIP 结合模式解析](https://www.bohrium.com/apps/plip) | 1.0.1 | [`apps/plip/`](apps/plip/) |
| [PROPKA 3 蛋白质 pKa 预测](https://www.bohrium.com/apps/propka) | 1.0.0 | [`apps/propka/`](apps/propka/) |
| [蛋白质拉氏图](https://www.bohrium.com/apps/ramachandran-plot) | 1.0.0 | [`apps/ramachandran-plot/`](apps/ramachandran-plot/) |
| [蛋白结构 RMSD 计算](https://www.bohrium.com/apps/rmsd-calculator) | 1.0.0 | [`apps/rmsd-calculator/`](apps/rmsd-calculator/) |
| [溶剂可及表面积计算](https://www.bohrium.com/apps/sasa-calculator) | 1.0.0 | [`apps/sasa-calculator/`](apps/sasa-calculator/) |
| [氨基酸三字母转单字母](https://www.bohrium.com/apps/three-to-one) | 1.0.0 | [`apps/three-to-one/`](apps/three-to-one/) |
| [文本转 FASTA](https://www.bohrium.com/apps/txt-to-fasta) | 1.0.0 | [`apps/txt-to-fasta/`](apps/txt-to-fasta/) |

## 未上架项目

| 项目 | 玻尔状态 | 源码目录 |
| --- | --- | --- |
| 蛋白质脂肪族指数 | [1.1.0 待发布](https://www.bohrium.com/developer/detail/protein-aliphatic-index?tab=versions) | [`apps/aliphatic-index/`](apps/aliphatic-index/) |
| PoseBusters 对接姿势质量检查 | [1.1.0 待发布](https://www.bohrium.com/developer/detail/posebusters-pose-validator?tab=versions) | [`apps/posebusters/`](apps/posebusters/) |

各应用的验证记录见各自目录下的 `VERIFICATION.md`：

- PLIP：1VSN 13 个相互作用（氢键 7、疏水 4、卤键 2）；3MXF 的目标配体 JQ1 14 个（含 ASN140 经典氢键）。
  见 [`apps/plip/VERIFICATION.md`](apps/plip/VERIFICATION.md)
- PoseBusters：4 个晶体基准结构 28 项全过；两个人造缺陷姿势分别被对应分组精准抓出；
  配体剥离逻辑与官方预处理文件等价。见 [`apps/posebusters/VERIFICATION.md`](apps/posebusters/VERIFICATION.md)

## 如何加一个新应用

1. 在 `apps/` 下新建目录，名字用小写短横线，如 `apps/<name>/`。
2. 每个应用自成一体，至少包含：
   - `README.md` 说明应用用途和上游实现。
   - `Dockerfile` 定义专属镜像和依赖版本。
   - `launching.py` 声明玻尔表单和运行入口。
   - `bohrium/app.json` 保存简介、标签、版本和镜像绑定。
   - `bohrium/docs/` 保存中英文介绍及使用手册。
3. 别在应用之间共用会变的代码；共用的说明只写在仓库根 README 这里。
4. 构建并推送专属项目镜像，确认平台状态可用后绑定 App 版本。计算测试按发布要求安排。
5. 上架后核对 App 广场中的标识、版本与 `bohrium/app.json`，更新本页中英文清单。

## 目录结构

```
.
├── README.md          本文件
├── apps/
│   ├── plip/          PLIP 蛋白-配体相互作用分析（CPU）
│   ├── posebusters/   PoseBusters 对接姿势质量检查（CPU）
│   │   ├── README.md
│   │   ├── VERIFICATION.md
│   │   ├── run_posebusters.py   计算入口（CLI）
│   │   ├── launching.py         玻尔离线任务入口
│   │   ├── examples/            一键验证脚本 + 已验证产物
│   │   └── bohrium/             app.json + 双语手册和部署说明
│   ├── boltz2/        Boltz-2 共折叠与亲和力预测（GPU）
│   └── openfold3/     OpenFold3 结构预测（GPU）
└── (未来：apps/<下一个应用>/)
```

## 许可 License

- 本仓库的封装代码与文档：MIT License（见仓库根 LICENSE）。
- 各应用依赖的第三方工具按其自身许可使用：PLIP 为 GNU GPLv2，使用时请保留其引用和许可说明（见 `apps/plip/README.md` 的“许可与引用”一节）。

---

<a id="english"></a>
## English

This repository contains the source for ZhuYanTech's Bohrium apps. The catalog records each app's publication status.
**No separate repo per app**: a new app is a new folder under `apps/`.

> Standing rule: Bohrium has its own compute engine. We only build and publish apps;
> users run them on Bohrium compute and pay Bohrium. Apps with a PDB ID field can retrieve
> public structure data. This repository contains no credentials.

Repository: https://github.com/ZhuYanTech/bohrium-apps

## Published apps

[Current batch release checklist · 2026-12-03](RELEASE-2026-12-03.md)

[Current batch release checklist](RELEASE-2026-12-01.md)

Bohrium Marketplace listings, public pages, and published versions were verified on 2026-12-01.

| Bohrium app | Published version | Source directory |
| --- | --- | --- |
| [Fpocket Geometric Pocket Analysis](https://www.bohrium.com/apps/fpocket) | 1.0.0 | [apps/fpocket/](apps/fpocket/) |
| [US-align Structure Alignment](https://www.bohrium.com/apps/usalign) | 1.0.0 | [apps/usalign/](apps/usalign/) |
| [DockQ Structural Comparison](https://www.bohrium.com/apps/dockq) | 1.0.0 | [apps/dockq/](apps/dockq/) |
| [RAxML-NG Phylogenetic Inference](https://www.bohrium.com/apps/raxml-ng) | 1.0.0 | [apps/raxml-ng/](apps/raxml-ng/) |
| [PDB to MOL2](https://www.bohrium.com/apps/pdb-to-mol2) | 1.0.0 | [apps/pdb-to-mol2/](apps/pdb-to-mol2/) |
| [PDB to SDF](https://www.bohrium.com/apps/pdb-to-sdf) | 1.0.0 | [apps/pdb-to-sdf/](apps/pdb-to-sdf/) |
| [Protein and Peptide Isoelectric Point](https://www.bohrium.com/apps/isoelectric-point-calculator) | 1.0.0 | [apps/isoelectric-point-calculator/](apps/isoelectric-point-calculator/) |
| [SMILES to PDBQT](https://www.bohrium.com/apps/smiles-to-pdbqt) | 1.0.0 | [apps/smiles-to-pdbqt/](apps/smiles-to-pdbqt/) |
| [MAFFT Multiple Sequence Alignment](https://www.bohrium.com/apps/mafft) | 1.0.0 | [apps/mafft/](apps/mafft/) |
| [SDF to PDBQT](https://www.bohrium.com/apps/sdf-to-pdbqt) | 1.0.0 | [apps/sdf-to-pdbqt/](apps/sdf-to-pdbqt/) |
| [Peptide Cleavage Site Mapping](https://www.bohrium.com/apps/peptide-cutter) | 1.0.0 | [apps/peptide-cutter/](apps/peptide-cutter/) |
| [SMILES to MOL2](https://www.bohrium.com/apps/smiles-to-mol2) | 1.0.0 | [apps/smiles-to-mol2/](apps/smiles-to-mol2/) |
| [SDF to SMILES](https://www.bohrium.com/apps/sdf-to-smiles) | 1.0.0 | [apps/sdf-to-smiles/](apps/sdf-to-smiles/) |
| [Protein Physicochemical Parameters](https://www.bohrium.com/apps/protein-parameters) | 1.0.0 | [apps/protein-parameters/](apps/protein-parameters/) |
| [PDB Structure Download](https://www.bohrium.com/apps/pdb-download) | 1.0.0 | [apps/pdb-download/](apps/pdb-download/) |
| [RNA to DNA Notation](https://www.bohrium.com/apps/rna-to-dna) | 1.0.0 | [apps/rna-to-dna/](apps/rna-to-dna/) |
| [CSV to FASTA](https://www.bohrium.com/apps/csv-to-fasta) | 1.0.0 | [apps/csv-to-fasta/](apps/csv-to-fasta/) |
| [Open Reading Frame Finder](https://www.bohrium.com/apps/orf-finder) | 1.0.0 | [apps/orf-finder/](apps/orf-finder/) |
| [FASTA to FASTQ](https://www.bohrium.com/apps/fasta-to-fastq) | 1.0.0 | [apps/fasta-to-fastq/](apps/fasta-to-fastq/) |
| [Amino Acid Composition](https://www.bohrium.com/apps/amino-acid-composition) | 1.0.0 | [apps/amino-acid-composition/](apps/amino-acid-composition/) |
| [DSSP Protein Secondary Structure](https://www.bohrium.com/apps/dssp) | 1.0.0 | [apps/dssp/](apps/dssp/) |
| [Molecular Dynamics Trajectory Analysis](https://www.bohrium.com/apps/md-trajectory-analysis) | 1.0.0 | [apps/md-trajectory-analysis/](apps/md-trajectory-analysis/) |
| [PeptideBuilder Idealized Peptide Geometry](https://www.bohrium.com/apps/peptidebuilder) | 1.0.0 | [apps/peptidebuilder/](apps/peptidebuilder/) |
| [Multi-format FASTA Converter](https://www.bohrium.com/apps/fasta-converter) | 1.0.0 | [apps/fasta-converter/](apps/fasta-converter/) |
| [MOL2 to SMILES Converter](https://www.bohrium.com/apps/mol2-to-smiles) | 1.0.0 | [apps/mol2-to-smiles/](apps/mol2-to-smiles/) |
| [PDBFixer Structure Repair](https://www.bohrium.com/apps/pdb-fixer) | 1.0.0 | [apps/pdb-fixer/](apps/pdb-fixer/) |
| [IQ-TREE Maximum Likelihood Phylogeny](https://www.bohrium.com/apps/iq-tree) | 1.0.0 | [apps/iq-tree/](apps/iq-tree/) |
| [PDB2PQR Electrostatics Preparation](https://www.bohrium.com/apps/pdb2pqr) | 1.0.0 | [apps/pdb2pqr/](apps/pdb2pqr/) |
| [Multi-scale Protein Hydrophobicity Plot](https://www.bohrium.com/apps/hydrophobicity-plot) | 1.0.0 | [apps/hydrophobicity-plot/](apps/hydrophobicity-plot/) |
| [DNA to Protein Translation](https://www.bohrium.com/apps/dna-to-protein) | 1.0.0 | [apps/dna-to-protein/](apps/dna-to-protein/) |
| [Protein Sequence Stability Metrics](https://www.bohrium.com/apps/protein-stability) | 1.0.0 | [apps/protein-stability/](apps/protein-stability/) |
| [Clustal Omega Multiple Sequence Alignment](https://www.bohrium.com/apps/clustal-omega) | 1.0.0 | [apps/clustal-omega/](apps/clustal-omega/) |
| [SMILES to PDB Converter](https://www.bohrium.com/apps/smiles-to-pdb) | 1.0.0 | [apps/smiles-to-pdb/](apps/smiles-to-pdb/) |
| [SMILES to SDF Converter](https://www.bohrium.com/apps/smiles-to-sdf) | 1.0.0 | [apps/smiles-to-sdf/](apps/smiles-to-sdf/) |
| [Molecular Descriptors](https://www.bohrium.com/apps/molecular-descriptors) | 1.0.0 | [apps/molecular-descriptors/](apps/molecular-descriptors/) |
| [Protein Net Charge Plot](https://www.bohrium.com/apps/charge-plot) | 1.0.0 | [apps/charge-plot/](apps/charge-plot/) |
| [Chou-Fasman Secondary Structure](https://www.bohrium.com/apps/chou-fasman) | 1.0.0 | [apps/chou-fasman/](apps/chou-fasman/) |
| [SDF to PDB Converter](https://www.bohrium.com/apps/sdf-to-pdb) | 1.0.0 | [apps/sdf-to-pdb/](apps/sdf-to-pdb/) |
| [DNA to RNA Sequence Conversion](https://www.bohrium.com/apps/dna-to-rna) | 1.0.0 | [apps/dna-to-rna/](apps/dna-to-rna/) |
| [FASTA File Splitter](https://www.bohrium.com/apps/fasta-splitter) | 1.0.0 | [apps/fasta-splitter/](apps/fasta-splitter/) |
| [Boltz-2 Co-folding & Affinity](https://www.bohrium.com/apps/boltz2-cofolding-affinity) | 1.0.0 | [`apps/boltz2/`](apps/boltz2/) |
| [Protein Hydropathy Plot](https://www.bohrium.com/apps/hydropathy-plot) | 1.0.0 | [`apps/hydropathy-plot/`](apps/hydropathy-plot/) |
| [Lipinski Rule of Five](https://www.bohrium.com/apps/lipinskis-rule-of-5) | 1.0.0 | [`apps/lipinskis-rule-of-5/`](apps/lipinskis-rule-of-5/) |
| [Open Babel Molecular Converter](https://www.bohrium.com/apps/open-babel) | 1.0.0 | [`apps/open-babel/`](apps/open-babel/) |
| [OpenFold3 Structure Prediction](https://www.bohrium.com/apps/openfold3-structure-prediction) | 1.0.0 | [`apps/openfold3/`](apps/openfold3/) |
| [PDB to FASTA Converter](https://www.bohrium.com/apps/pdb-to-fasta) | 1.0.0 | [`apps/pdb-to-fasta/`](apps/pdb-to-fasta/) |
| [Peptide Digest Mass Calculator](https://www.bohrium.com/apps/peptide-mass) | 1.0.0 | [`apps/peptide-mass/`](apps/peptide-mass/) |
| [PLIP Protein-Ligand Interaction Profiler](https://www.bohrium.com/apps/plip) | 1.0.1 | [`apps/plip/`](apps/plip/) |
| [PROPKA 3 Protein pKa](https://www.bohrium.com/apps/propka) | 1.0.0 | [`apps/propka/`](apps/propka/) |
| [Ramachandran Plot](https://www.bohrium.com/apps/ramachandran-plot) | 1.0.0 | [`apps/ramachandran-plot/`](apps/ramachandran-plot/) |
| [Protein Structure RMSD Calculator](https://www.bohrium.com/apps/rmsd-calculator) | 1.0.0 | [`apps/rmsd-calculator/`](apps/rmsd-calculator/) |
| [Solvent Accessible Surface Area](https://www.bohrium.com/apps/sasa-calculator) | 1.0.0 | [`apps/sasa-calculator/`](apps/sasa-calculator/) |
| [Three-to-One Amino Acid Converter](https://www.bohrium.com/apps/three-to-one) | 1.0.0 | [`apps/three-to-one/`](apps/three-to-one/) |
| [Text to FASTA Converter](https://www.bohrium.com/apps/txt-to-fasta) | 1.0.0 | [`apps/txt-to-fasta/`](apps/txt-to-fasta/) |

## Unlisted projects

| Project | Bohrium status | Source directory |
| --- | --- | --- |
| Protein Aliphatic Index | [1.1.0 Ready to publish](https://www.bohrium.com/developer/detail/protein-aliphatic-index?tab=versions) | [`apps/aliphatic-index/`](apps/aliphatic-index/) |
| PoseBusters Docking Pose Validator | [1.1.0 Ready to publish](https://www.bohrium.com/developer/detail/posebusters-pose-validator?tab=versions) | [`apps/posebusters/`](apps/posebusters/) |

See the [app directories](apps/) for usage guides and available verification records.

## Adding a new app

1. Create `apps/<name>/` (lowercase, hyphenated).
2. Each app is self-contained and must include at minimum:
   - `README.md` describes the app and its upstream implementation.
   - `Dockerfile` defines the dedicated image and dependency versions.
   - `launching.py` defines the Bohrium form and entry point.
   - `bohrium/app.json` records descriptions, tags, version and image binding.
   - `bohrium/docs/` contains the introduction and user guide in Chinese and English.
3. Don't share mutable code between apps; shared guidance lives only in this root README.
4. Build and push a dedicated project image. Confirm it is available before binding it to the app version. Run scientific tests when the release calls for them.
5. After publication, verify the Marketplace identifier and version against `bohrium/app.json` and update both catalogs above.

## License

- Wrapper code and docs in this repo: MIT License (see root LICENSE).
- Third-party tools used by each app keep their own licenses: PLIP is GNU GPLv2 — keep its citation and license notice (see `apps/plip/README.md`).
