# PLIP offline app image for Bohrium.
# Use Python 3.12 for the pinned NumPy version.
# Build: docker build -t plip-bohrium-app:1.0 .
FROM python:3.12-slim

LABEL org.opencontainers.image.title="PLIP 蛋白-配体相互作用分析（玻尔 App）"
LABEL org.opencontainers.image.description="PLIP 3.0.1, GPLv2. Upload PDB / PDB ID, output interaction table + Chinese report."
LABEL org.opencontainers.image.source="https://github.com/pharmai/plip"

ENV PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

# Install the Open Babel runtime library and Bohrium SSH components.
RUN apt-get update && apt-get install -y --no-install-recommends \
        libgomp1 \
        openssh-server \
        supervisor \
        net-tools \
        curl \
    && rm -rf /var/lib/apt/lists/*

# Install the pinned PLIP, Open Babel, NumPy, and lxml versions.
COPY requirements-plip.txt ./
RUN pip install --no-cache-dir -r requirements-plip.txt

# Install the Launching SDK for offline tasks.
COPY requirements-launching.txt ./
RUN pip install --no-cache-dir -r requirements-launching.txt

COPY run_plip.py launching.py ./

# Run the app as an unprivileged user.
RUN useradd -m -u 10001 plipuser && chown -R plipuser:plipuser /app
USER plipuser

ENTRYPOINT ["python", "run_plip.py"]
# Use /app/launching.py as the entry point when creating an app version.
CMD ["--help"]

# The rolling upstream image is available for manual troubleshooting.
