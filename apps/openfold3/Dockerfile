# OpenFold3 structure prediction for Bohrium offline tasks.
# Submit this recipe with the official remote builder.
# Set APP_SOURCE_REF to a full Git commit that has been pushed.
# Runtime: Python 3.10, PyTorch 2.10, and CUDA 12.9.
FROM registry.dp.tech/public/ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive \
    TZ=UTC \
    OPENFOLD_CACHE=/opt/openfold3-cache \
    NVIDIA_VISIBLE_DEVICES=all \
    NVIDIA_DRIVER_CAPABILITIES=compute,utility \
    LANG=C.UTF-8 \
    LC_ALL=C.UTF-8

# Install Python 3.10, build tools, Bohrium SSH components, Git, and curl.
RUN apt-get update -qq && apt-get install -y --no-install-recommends \
    python3.10 python3-pip python3.10-dev build-essential \
    openssh-server supervisor net-tools ca-certificates curl git \
    && rm -rf /var/lib/apt/lists/* \
    && python3 -m pip install --no-cache-dir --upgrade pip

ARG APP_SOURCE_REF
LABEL org.opencontainers.image.revision="${APP_SOURCE_REF}"
WORKDIR /app
# Pin the wrapper source and record its Git revision in the image.
RUN test "${#APP_SOURCE_REF}" -eq 40 && \
    git init -q /tmp/bohrium-apps && \
    git -C /tmp/bohrium-apps fetch -q --depth 1 https://github.com/ZhuYanTech/bohrium-apps "${APP_SOURCE_REF}" && \
    git -C /tmp/bohrium-apps archive FETCH_HEAD:apps/openfold3 | tar -x \
      build.sh launching.py run_openfold3.py requirements-openfold3.txt requirements-launching.txt && \
    printf '%s\n' "${APP_SOURCE_REF}" > /app/source-revision && \
    chmod +x /app/build.sh /app/run_openfold3.py /app/launching.py && \
    rm -rf /tmp/bohrium-apps

# Use separate layers for dependencies and checkpoint parts to limit layer size.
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

# The wrapper passes the selected checkpoint path explicitly.
ENTRYPOINT ["python3", "run_openfold3.py"]
CMD ["--help"]
