# OpenFold3 验收记录

## 项目镜像

2026-12-01，XLab-Project 的 `openfold3:1.1` 完成构建和推送，镜像状态为「可用」。
构建编号 `204449`，使用 Git 提交 [`63e7140`](https://github.com/ZhuYanTech/bohrium-apps/commit/63e714070730226b183f66dc0d01f19b38ea9e3e)。
镜像摘要为 `sha256:f5da9acc7f6cb941adbacfe3478ecee506a44d08b68fb26daceddf9df4b18a4d`。
[自定义镜像](https://www.bohrium.com/web-images/custom)

构建日志确认 OpenFold3 0.5.0、PyTorch 2.10.0、CUDA 12.9、化学组分字典、
四份检查点分片、Open Babel 和 Launching 入口均通过检查。

## 测试

- 本地 `examples/test_run.sh` 通过 33 项。受本机依赖和联网条件限制，跳过了 SDF 转换和 RCSB 查询两项。
- 玻尔零价 CPU 任务 `c1b2db0c8b44495fb56f9b7b3e820de5` 从上述镜像启动并以退出码 0 结束。
  下载产物核对了 76 残基泛素输入、CIF 默认值、每种子 5 个扩散样本、18 个表单字段和镜像源提交。
- `examples/ubiquitin-1ubq/canned/` 为预置置信度数据，用于验证结果解析。
- 按本次发布要求，沿用镜像自检和入口检查作为验收范围。

## App 版本

标准离线任务 `openfold3-structure-prediction` 的版本 `1.0.0` 已发布，
App 状态为「已上线」，入口为 `/app/launching.py`，解释器为 `/usr/bin/python3`。
核对了广场搜索标识、公开详情页、介绍和使用手册。
[公开 App](https://www.bohrium.com/apps/openfold3-structure-prediction) · [开发者版本页](https://www.bohrium.com/developer/detail/openfold3-structure-prediction?tab=versions)

重新打开开发者页面并切换语言，确认中文、英文的介绍和帮助均可正常显示。
回读的四份 Markdown 与仓库 `bohrium/docs/` 的文件逐份一致。
[App 介绍](https://www.bohrium.com/developer/detail/openfold3-structure-prediction?tab=introduction)
· [帮助文档](https://www.bohrium.com/developer/detail/openfold3-structure-prediction?tab=guide)
