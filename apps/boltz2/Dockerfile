# Bohrium project image for the official remote builder.
# Set APP_SOURCE_REF to a full Git commit that has been pushed.
FROM registry.dp.tech/public/ubuntu:22.04

ARG APP_SOURCE_REF
LABEL org.opencontainers.image.title="Boltz-2 Bohrium App" \
      org.opencontainers.image.source="https://github.com/ZhuYanTech/bohrium-apps" \
      org.opencontainers.image.revision="${APP_SOURCE_REF}"

ENV PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1 DEBIAN_FRONTEND=noninteractive \
    BOLTZ_CACHE=/opt/boltz-cache NVIDIA_VISIBLE_DEVICES=all \
    NVIDIA_DRIVER_CAPABILITIES=compute,utility
WORKDIR /app

RUN apt-get update -qq && apt-get install -y --no-install-recommends \
    python3.10 python3.10-dev python3-pip build-essential \
    openssh-server supervisor net-tools ca-certificates curl git \
    && rm -rf /var/lib/apt/lists/* \
    && python3 -m pip install --upgrade pip

RUN test "${#APP_SOURCE_REF}" -eq 40 && \
    git init -q /tmp/bohrium-apps && \
    git -C /tmp/bohrium-apps fetch -q --depth 1 https://github.com/ZhuYanTech/bohrium-apps "${APP_SOURCE_REF}" && \
    git -C /tmp/bohrium-apps archive FETCH_HEAD:apps/boltz2 | tar -x \
      build-assets.sh launching.py run_boltz2.py requirements-boltz2.txt requirements-launching.txt && \
    printf '%s\n' "${APP_SOURCE_REF}" > /app/source-revision && \
    chmod +x /app/launching.py && rm -rf /tmp/bohrium-apps

# Install one CUDA dependency group per layer using PyTorch wheel metadata.
ENV TORCH_INDEX=https://download.pytorch.org/whl/cu128
RUN python3 -m pip install --index-url "$TORCH_INDEX" nvidia-cudnn-cu12==9.7.1.26
RUN python3 -m pip install --index-url "$TORCH_INDEX" nvidia-cublas-cu12==12.8.3.14 nvidia-cusolver-cu12==11.7.2.55
RUN python3 -m pip install --index-url "$TORCH_INDEX" nvidia-cusparse-cu12==12.5.7.53 nvidia-nccl-cu12==2.26.2 nvidia-cufft-cu12==11.3.3.41
RUN python3 -m pip install --index-url "$TORCH_INDEX" nvidia-cuda-nvrtc-cu12==12.8.61 \
    nvidia-cuda-runtime-cu12==12.8.57 nvidia-cuda-cupti-cu12==12.8.57 nvidia-curand-cu12==10.3.9.55 \
    nvidia-cusparselt-cu12==0.6.3 nvidia-nvtx-cu12==12.8.55 nvidia-nvjitlink-cu12==12.8.61 nvidia-cufile-cu12==1.13.0.11
RUN python3 -m pip install --no-deps --index-url "$TORCH_INDEX" torch==2.7.1+cu128
RUN python3 -m pip install triton==3.3.1 filelock "typing-extensions>=4.10.0" "sympy>=1.13.3" networkx jinja2 fsspec
RUN python3 -m pip install -r requirements-boltz2.txt -r requirements-launching.txt && python3 -m pip check

RUN bash /app/build-assets.sh boltz2_conf.ckpt 0
RUN bash /app/build-assets.sh boltz2_conf.ckpt 1
RUN bash /app/build-assets.sh boltz2_conf.ckpt 2
RUN bash /app/build-assets.sh boltz2_conf.ckpt 3
RUN bash /app/build-assets.sh boltz2_aff.ckpt 0
RUN bash /app/build-assets.sh boltz2_aff.ckpt 1
RUN bash /app/build-assets.sh boltz2_aff.ckpt 2
RUN bash /app/build-assets.sh boltz2_aff.ckpt 3
RUN bash /app/build-assets.sh mols.tar 0
RUN bash /app/build-assets.sh mols.tar 1
RUN bash /app/build-assets.sh mols.tar 2
RUN bash /app/build-assets.sh mols.tar 3
RUN bash /app/build-assets.sh verify && \
    python3 -c "import torch; assert torch.__version__ == '2.7.1+cu128'; assert torch.version.cuda == '12.8'" && \
    boltz predict --help >/dev/null && \
    python3 -c "from launching import Boltz2Options; assert Boltz2Options.schema()['properties']" && \
    useradd -m -u 10001 boltzuser && chown boltzuser:boltzuser /app
USER boltzuser

ENTRYPOINT ["python3", "/app/run_boltz2.py"]
CMD ["--help"]
