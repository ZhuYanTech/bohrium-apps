# PoseBusters 玻尔部署

当前 App 版本 `1.1.0` 已绑定专属项目镜像，状态为「待发布」。

专属项目镜像使用 `zhuyan-xlab/posebusters`，App 标识为 `posebusters-pose-validator`。标准离线任务使用 CPU。应用元数据见 [app.json](app.json)，App 的双语介绍及帮助见 [docs/](docs/)。

## 构建与推送

先检查项目中现有镜像的版本与摘要。需要构建时，在 `apps/posebusters/` 下执行：

```bash
bohr auth status --verify
bohr project list
docker build --platform linux/amd64 -t posebusters:1.1.0 .
docker run --rm --platform linux/amd64 posebusters:1.1.0 bash /app/examples/test_run.sh
bohr image push posebusters:1.1.0 zhuyan-xlab/posebusters:1.1.0 \
  --project-id 4812217 -o json
```

项目 ID 示例对应 XLab-Project。构建过程直接运行 Launching 入口，检查内置 1IA1 基准的 28 项是否全部通过。推送成功时，记录回执的 `id`、`imageUrl`、`status: 1` 和 `digest`。

## 绑定到开发者中心

1. 在[开发者版本页](https://www.bohrium.com/developer/detail/posebusters-pose-validator?tab=versions)打开 App，选择项目中的专属镜像 `zhuyan-xlab/posebusters:1.1.0`。入口为 `/app/launching.py`，解释器为 `/usr/local/bin/python3`，架构为 `linux/amd64`。
2. 补全 App 的双语描述、标签、介绍与帮助。刷新后分别检查中英文页和 GitHub 来源链接。
3. App 版本进入「待发布」后，打开「查看测试链接」，检查姿势、受体、参考配体等输入。上传同一晶体配体作为待检查姿势及参考，并上传对应受体文件。核对 `summary.csv`、`results.csv` 和 `report_zh.md`。

## 在镜像内复现样例

以下命令可以作为批处理的任务命令，样例来自容器内置的 PoseBusters 公开测试集：

```bash
set -e
ds="$(python -c 'import pathlib, posebusters; print(pathlib.Path(posebusters.__file__).parent / "datasets/pdb/1ia1")')"
python /app/launching.py --mol_pred "$ds/1ia1_ligand.sdf" \
  --protein_file "$ds/1ia1_protein_one_lig_removed.pdb" \
  --mol_true "$ds/1ia1_ligand.sdf" --output_dir ./output
```

预期 `summary.csv` 仅有一个姿势，28 项全部通过，`PB_valid` 为「是」。测试页提交受余额限制时，可使用相同项目和镜像在批处理的免费 CPU 机型验算，确认当前报价和计费方式后再提交。
