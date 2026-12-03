ARG RUNTIME_IMAGE=python:3.11-slim-bookworm
FROM ${RUNTIME_IMAGE}
ARG PREPARED_RUNTIME=0
ARG APP_SOURCE_REF
LABEL org.opencontainers.image.source="https://github.com/ZhuYanTech/bohrium-apps" \
      org.opencontainers.image.revision="${APP_SOURCE_REF}"
ENV PYTHONUNBUFFERED=1
WORKDIR /app

# Set up the platform runtime when using an unprepared base.
COPY requirements.txt ./
RUN if [ "$PREPARED_RUNTIME" = "0" ]; then \
        apt-get -o APT::Update::Error-Mode=any update -qq && \
        apt-get install -y -qq --no-install-recommends ca-certificates openssh-server supervisor net-tools && \
        rm -rf /var/lib/apt/lists/* /etc/ssh/ssh_host_*_key* && \
        python3 -m pip install --no-cache-dir -r requirements.txt; \
    fi

# Install the pinned upstream Linux package prepared in the build context.
COPY native/ /opt/native/
# Copy the standalone application.
COPY launching.py tool.py /app/
