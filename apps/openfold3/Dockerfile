# OpenFold3 结构预测（玻尔离线任务 App）
# 构建方式：粘贴至玻尔「自定义镜像」的 Dockerfile 输入框。
# 在网页提交时把 APP_SOURCE_REF 的默认值改成已推送的完整提交号。
# 基础环境：Python 3.10、PyTorch 2.10、CUDA 12.9（OpenFold3 推荐环境）。
FROM registry.dp.tech/public/ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive \
    TZ=UTC \
    OPENFOLD_CACHE=/opt/openfold3-cache \
    NVIDIA_VISIBLE_DEVICES=all \
    NVIDIA_DRIVER_CAPABILITIES=compute,utility \
    LANG=C.UTF-8 \
    LC_ALL=C.UTF-8

# 1) 系统依赖：Python 3.10、构建工具、SSH 组件（玻尔镜像必需）、git/curl
RUN apt-get update -qq && apt-get install -y --no-install-recommends \
    python3.10 python3-pip python3.10-dev build-essential \
    openssh-server supervisor net-tools ca-certificates curl git \
    && rm -rf /var/lib/apt/lists/* \
    && python3 -m pip install --no-cache-dir --upgrade pip

ARG APP_SOURCE_REF
LABEL org.opencontainers.image.revision="${APP_SOURCE_REF}"
WORKDIR /app
# 2) 固定封装源码版本。记录提交号供运行时回读。
RUN test "${#APP_SOURCE_REF}" -eq 40 && \
    git init -q /tmp/bohrium-apps && \
    git -C /tmp/bohrium-apps fetch -q --depth 1 https://github.com/ZhuYanTech/bohrium-apps "${APP_SOURCE_REF}" && \
    git -C /tmp/bohrium-apps archive FETCH_HEAD:apps/openfold3 | tar -x \
      build.sh launching.py run_openfold3.py requirements-openfold3.txt requirements-launching.txt && \
    printf '%s\n' "${APP_SOURCE_REF}" > /app/source-revision && \
    chmod +x /app/build.sh /app/run_openfold3.py /app/launching.py && \
    rm -rf /tmp/bohrium-apps

# 3) 依赖和检查点分层上传，避免镜像仓库拒绝大层。
RUN bash /app/build.sh torch-a
RUN bash /app/build.sh torch-b
RUN bash /app/build.sh torch-c
RUN bash /app/build.sh torch-d
RUN bash /app/build.sh torch-wheel
RUN bash /app/build.sh torch-extra
RUN bash /app/build.sh openfold3
RUN bash /app/build.sh openbabel
RUN bash /app/build.sh checkpoint-part 0
RUN bash /app/build.sh checkpoint-part 1
RUN bash /app/build.sh checkpoint-part 2
RUN bash /app/build.sh checkpoint-part 3
RUN bash /app/build.sh init

# 4) 镜像内默认用 --inference-ckpt-path 显式指定检查点（不依赖默认检查点名）
ENTRYPOINT ["python3", "run_openfold3.py"]
CMD ["--help"]
