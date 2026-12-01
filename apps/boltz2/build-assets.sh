#!/usr/bin/env bash
# 将发布的模型文件拆成独立镜像层，并核对原始文件的 SHA-256。
set -euo pipefail

cache="${BOLTZ_CACHE:-/opt/boltz-cache}"
source_url=https://huggingface.co/boltz-community/boltz-2/resolve/6fdef46d763fee7fbb83ca5501ccceff43b85607
part_size=600000000
files=(boltz2_conf.ckpt boltz2_aff.ckpt mols.tar)
sizes=(2286561469 2062139170 1855662080)
checksums=(
  090e82ac8c92f5e943fa1b39e7410a44027bea7243c0bbb3caa67a77fc1428e1
  dcc5cd3722b1c9eaa34267e4ae32f55cbbf1963f4c19319381ccfa30fdd2ca9e
  39e076d96dbec6b4e86982bbda16f3a53a2a60c9bdc17828d88f6f9a0c7d1fd7
)

if [[ "${1:-}" == verify ]]; then
  for index in "${!files[@]}"; do
    printf '核对 %s\n' "${files[$index]}"
    cat "$cache/${files[$index]}".part.{0,1,2,3} |
      sha256sum --check <(printf '%s  -\n' "${checksums[$index]}")
  done
  exit
fi

case "${1:-}" in
  boltz2_conf.ckpt) index=0 ;;
  boltz2_aff.ckpt) index=1 ;;
  mols.tar) index=2 ;;
  *) echo "未知模型文件：${1:-}" >&2; exit 2 ;;
esac
part="${2:-}"
if [[ ! "$part" =~ ^[0-3]$ ]]; then
  echo "分片序号必须为 0 至 3" >&2
  exit 2
fi
name="${files[$index]}"
size="${sizes[$index]}"
first=$((part * part_size))
last=$((first + part_size - 1))
if (( last >= size )); then last=$((size - 1)); fi
mkdir -p "$cache"
path="$cache/$name.part.$part"
echo "下载 $name 分片 $part（字节 $first 至 $last）"
curl -fsSL --retry 3 --range "$first-$last" -o "$path" "$source_url/$name"
test "$(stat -c%s "$path")" -eq "$((last - first + 1))"
