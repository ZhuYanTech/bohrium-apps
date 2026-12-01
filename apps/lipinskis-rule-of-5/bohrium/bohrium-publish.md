# Lipinski 五规则 · 1.0.0

在此应用目录执行构建和容器验收。

```bash
docker build --platform linux/amd64 -t lipinskis-rule-of-5:1.0.0 .
docker run --rm --platform linux/amd64 lipinskis-rule-of-5:1.0.0 bash examples/test_run.sh
```

构建新版本时将专属镜像推送至玻尔项目。当前版本及测试页见下方链接。

```bash
bohr image push lipinskis-rule-of-5:1.0.0 zhuyan-xlab/lipinskis-rule-of-5:1.0.0 --project-id <project-id> -o json
```

- App 版本直接绑定项目中的 `zhuyan-xlab/lipinskis-rule-of-5:1.0.0`，架构 `linux/amd64`。
- App 类型为标准离线任务，使用该专属镜像，入口为 `/app/launching.py`，解释器为 `/usr/local/bin/python3`。
- [字段声明](schema.json)来自镜像的 Launching 入口。主结果是 `lipinski.csv`。保存 [中英文介绍及帮助](docs/)后检查版本测试页。
- [公开 App](https://www.bohrium.com/apps/lipinskis-rule-of-5) · [App 版本](https://www.bohrium.com/developer/detail/lipinskis-rule-of-5?tab=versions) · [版本测试页](https://www.bohrium.com/apps/lipinskis-rule-of-5/job?type=app&deploymentId=502433&mode=debug)
