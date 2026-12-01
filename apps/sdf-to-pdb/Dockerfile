FROM registry.dp.tech/public/ubuntu:22.04
ARG APP_SOURCE_REF
LABEL org.opencontainers.image.source="https://github.com/ZhuYanTech/bohrium-apps" \
      org.opencontainers.image.revision="${APP_SOURCE_REF}"
ENV DEBIAN_FRONTEND=noninteractive PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1

# Install the native converter and the Bohrium runtime dependencies.
RUN apt-get update -qq && apt-get install -y -qq --no-install-recommends \
    python3 python3-pip git ca-certificates openssh-server supervisor net-tools openbabel=3.1.1+dfsg-6ubuntu5 \
    && rm -rf /var/lib/apt/lists/* /etc/ssh/ssh_host_*_key*
WORKDIR /app

# Import only runtime files from the selected public Git revision.
RUN test "${#APP_SOURCE_REF}" -eq 40 && \
    git init -q /tmp/bohrium-apps && \
    git -C /tmp/bohrium-apps fetch -q --depth 1 https://github.com/ZhuYanTech/bohrium-apps "${APP_SOURCE_REF}" && \
    git -C /tmp/bohrium-apps archive FETCH_HEAD:apps/sdf-to-pdb | tar -x launching.py tool.py requirements.txt && \
    rm -rf /tmp/bohrium-apps
RUN python3 -m pip install -q -r requirements.txt
