# PROPKA 3 蛋白质 pKa 预测

对给定的蛋白结构调用开源 PROPKA 3.5.1，保留原生报告并导出结果表。支持上传结构和按 RCSB PDB 编号读取。

```bash
docker build --platform linux/amd64 -t propka:1.0.0 .
docker run --rm --platform linux/amd64 propka:1.0.0 bash examples/test_run.sh
```

容器入口是 `/app/launching.py`，解释器是 `/usr/local/bin/python3`。

[中文使用手册](bohrium/docs/help.zh.md)逐节翻译原使用说明，[英文使用手册](bohrium/docs/help.en.md)保留英文原文。玻尔实际操作见[应用介绍](bohrium/docs/introduction.zh.md#在玻尔上操作)。公开泛素结构 1UBQ 用于回归测试，样例沿用仓库已有的 RCSB 结构文件。

上游源码和许可证分别保存在 [jensengroup/propka v3.5.1](https://github.com/jensengroup/propka/tree/v3.5.1) 和 [LGPL-2.1](licenses/PROPKA-LGPL-2.1.txt)。
