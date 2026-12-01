# OpenFold3 发布步骤

App 标识为 `openfold3-structure-prediction`，类型为标准离线任务。项目镜像标签为 `1.1`。

## 1. 构建专属项目镜像

在应用目录中，通过玻尔官方命令行为 XLab-Project（4812217）构建 `openfold3:1.1`。
网页对以数字结尾的名称存在校验限制，命令行支持该标签。

```bash
revision="$(git rev-parse HEAD)"
sed "s/^ARG APP_SOURCE_REF$/ARG APP_SOURCE_REF=$revision/" Dockerfile > /tmp/openfold3.Dockerfile
bohr image build --mode remote --dockerfile /tmp/openfold3.Dockerfile \
  --name openfold3:1.1 --project-id 4812217 --wait --yes
```

PyTorch 组件分层安装。约 2.29 GB 的检查点分四层存储，运行时需要约 2.29 GB 的任务临时空间。
构建日志应包含依赖、入口及检查点大小检查，最终在[自定义镜像列表](https://www.bohrium.com/web-images/custom)
核对状态为「可用」。

镜像中心的构建无需本地 Docker；本地验证可用：

```bash
docker build --platform linux/amd64 --build-arg APP_SOURCE_REF="$(git rev-parse HEAD)" \
  -t zhuyan-xlab/openfold3:1.1 .
```

## 2. 测运行（玻尔节点，GPU）

用镜像在玻尔节点上跑一次示例：泛素 1UBQ（76 个残基，
`examples/ubiquitin-1ubq/sequence.fasta`），默认设置（1 种子、5 样本）。
确认 `summary.csv`、`predicted.cif`、`report_zh.md` 均已生成。
若节点无法访问 ColabFold 服务器，改用“关闭生成 MSA”或上传自备 `.a3m` 重跑。

## 3. 建 App（开发者中心）

打开开发者中心，创建 App，填入 `bohrium/app.json` 里的元数据：

- App ID：`openfold3-structure-prediction`
- App 名称：`OpenFold3 结构预测`
- 类型：标准离线任务
- 中英文描述：见 `app.json` 的 `description_zh` / `description_en`
- 新建版本：直接选择上一步验证过的 `openfold3:1.1` 项目镜像，
  EntryPoint 填 `/app/launching.py`，机型选 GPU（24 GB 显存起步，32 GB 推荐）

## 发布后检查

- App 详情页可正常打开，输入项与 `app.json` 一致
- 用 1UBQ 示例在 App 里跑一次，确认结果文件完整
- 常见问题：镜像推送报项目配额不足时，先确认项目里没有卡在 Building 状态的镜像记录
