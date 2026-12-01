FROM registry.dp.tech/public/ubuntu:22.04

ARG APP_SOURCE_REF
LABEL org.opencontainers.image.source="https://github.com/ZhuYanTech/bohrium-apps" \
      org.opencontainers.image.revision="${APP_SOURCE_REF}"
ENV DEBIAN_FRONTEND=noninteractive PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1 MAMBA_ROOT_PREFIX=/opt/mamba

RUN apt-get update -qq && apt-get install -y -qq --no-install-recommends \
    python3 python3-pip git curl ca-certificates openssh-server supervisor net-tools \
    && rm -rf /var/lib/apt/lists/* /etc/ssh/ssh_host_*_key*

# Keep the native application and its libraries in an isolated prefix.
RUN curl -fsSL --retry 4 https://github.com/mamba-org/micromamba-releases/releases/download/2.10.0-0/micromamba-linux-64 \
      -o /usr/local/bin/micromamba && \
    echo "701f39c06f8e6a670a0e186c8479b9e5c0502a2f0cda6cef65d83bdd2875e8bd  /usr/local/bin/micromamba" | sha256sum -c - && \
    chmod +x /usr/local/bin/micromamba && \
    micromamba create -y -p /opt/dssp --override-channels -c conda-forge 'dssp=4.5.8=py311h2df2771_1' && \
    micromamba clean -ya

WORKDIR /app
RUN test "${#APP_SOURCE_REF}" -eq 40 && \
    git init -q /tmp/app-source && \
    git -C /tmp/app-source fetch -q --depth 1 https://github.com/ZhuYanTech/bohrium-apps "${APP_SOURCE_REF}" && \
    git -C /tmp/app-source archive FETCH_HEAD:apps/dssp | tar -x launching.py tool.py requirements.txt && \
    rm -rf /tmp/app-source
RUN python3 -m pip install -q -r requirements.txt
