FROM registry.dp.tech/public/ubuntu:22.04

# Fetch the exact source revision used for this image.
ARG APP_SOURCE_REF
LABEL org.opencontainers.image.source="https://github.com/ZhuYanTech/bohrium-apps" \
      org.opencontainers.image.revision="${APP_SOURCE_REF}"
ENV DEBIAN_FRONTEND=noninteractive PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1
RUN apt-get update -qq && apt-get install -y -qq --no-install-recommends \
    python3 python3-pip git ca-certificates openssh-server supervisor net-tools \
    && rm -rf /var/lib/apt/lists/* /etc/ssh/ssh_host_*_key*
WORKDIR /app
RUN test "${#APP_SOURCE_REF}" -eq 40 && \
    git init -q /tmp/bohrium-apps && \
    git -C /tmp/bohrium-apps fetch -q --depth 1 https://github.com/ZhuYanTech/bohrium-apps "${APP_SOURCE_REF}" && \
    git -C /tmp/bohrium-apps archive FETCH_HEAD:apps/hydrophobicity-plot | tar -x launching.py tool.py requirements.txt && \
    rm -rf /tmp/bohrium-apps
RUN python3 -m pip install -q -r requirements.txt
