FROM node:22-bookworm-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends python3 python3-venv git ca-certificates \
    && rm -rf /var/lib/apt/lists/*

RUN python3 -m venv /opt/venv \
    && /opt/venv/bin/pip install --no-cache-dir "mcp==1.26.0" "mcp-server-git==2025.12.18"

RUN npm install --global "supergateway@4.2.1"

COPY start-lab.sh /usr/local/bin/start-lab.sh
RUN chmod 0555 /usr/local/bin/start-lab.sh

ENV PATH="/opt/venv/bin:${PATH}" \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

USER node
ENTRYPOINT ["/usr/local/bin/start-lab.sh"]
