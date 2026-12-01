FROM registry.dp.tech/public/ubuntu:22.04

ARG APP_SOURCE_REF
LABEL org.opencontainers.image.source="https://github.com/ZhuYanTech/bohrium-apps" \
      org.opencontainers.image.revision="${APP_SOURCE_REF}"
ENV DEBIAN_FRONTEND=noninteractive PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1 OMP_NUM_THREADS=1

RUN apt-get update -qq && apt-get install -y -qq --no-install-recommends \
    python3 python3-pip git curl ca-certificates libgomp1 openssh-server supervisor net-tools \
    && rm -rf /var/lib/apt/lists/* /etc/ssh/ssh_host_*_key*

# Install the upstream Linux x86_64 distribution and its accompanying files.
RUN curl -fsSL --retry 4 https://github.com/iqtree/iqtree3/releases/download/v3.1.4/iqtree-3.1.4-Linux.tar.gz \
      -o /tmp/iqtree.tar.gz && \
    echo "eb47d5e28c992d9b7abf61f94dcecde7897c6f36f8ddca1282bdc09f0e1d2457  /tmp/iqtree.tar.gz" | sha256sum -c - && \
    mkdir -p /opt/iqtree && tar -xzf /tmp/iqtree.tar.gz --strip-components=1 -C /opt/iqtree && \
    test -x /opt/iqtree/bin/iqtree3 && ln -s /opt/iqtree/bin/iqtree3 /usr/local/bin/iqtree3 && \
    rm /tmp/iqtree.tar.gz

WORKDIR /app
RUN test "${#APP_SOURCE_REF}" -eq 40 && \
    git init -q /tmp/app-source && \
    git -C /tmp/app-source fetch -q --depth 1 https://github.com/ZhuYanTech/bohrium-apps "${APP_SOURCE_REF}" && \
    git -C /tmp/app-source archive FETCH_HEAD:apps/iq-tree | tar -x launching.py tool.py requirements.txt && \
    rm -rf /tmp/app-source
RUN python3 -m pip install -q -r requirements.txt
