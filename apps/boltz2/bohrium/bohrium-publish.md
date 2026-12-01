# Boltz-2 玻尔部署

## 构建专属项目镜像

选择玻尔的 XLab-Project（4812217）。镜像名为 `boltz2:1.0`。
Dockerfile 按已推送的 Git 提交获取封装源码，命令在应用目录执行。

```bash
revision="$(git rev-parse HEAD)"
sed "s/^ARG APP_SOURCE_REF$/ARG APP_SOURCE_REF=$revision/" Dockerfile > /tmp/boltz2.Dockerfile
bohr image build --mode remote --dockerfile /tmp/boltz2.Dockerfile \
  --name boltz2:1.0 --project-id 4812217 --wait --yes
```

依赖和模型分层构建。构建时校验三个模型文件的 SHA-256，检查 Python 依赖、模型入口及玻尔表单声明。
项目镜像状态为「可用」后，保存构建编号、镜像地址及平台返回的摘要。
模型文件在任务临时目录还原，化学组分字典随后解包。建议任务环境预留至少 10 GB 临时空间。

## 绑定与验证

使用 [开发者中心](https://www.bohrium.com/developer) 的标准离线任务类型。
应用元数据见 `app.json`。新建 App 版本时直接选择经验证的项目镜像，
入口填写 `/app/launching.py`，解释器使用 `python3`，机型选择兼容 CUDA 12.8 的 GPU。

使用 `examples/` 中的样例验证配置、任务退出码、预测结构、置信度及报告。
开启亲和力选项时还需检查 `affinity.json`。上传自备比对文件可独立验证推理，
自动生成多序列比对（MSA）另行验证 ColabFold 连通性。
在 [验收记录](../VERIFICATION.md) 分别记录构建、GPU 样例、App 版本和公开状态。
