FROM node:22-bookworm-slim

ARG DC_VERSION
RUN test -n "$DC_VERSION" \
    && apt-get update \
    && apt-get install -y --no-install-recommends python3 make g++ \
    && npm install --global "@wonderwhy-er/desktop-commander@${DC_VERSION}" "supergateway@4.2.1" \
    && apt-get purge -y --auto-remove python3 make g++ \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /workspace
ENV HOME=/tmp/home
EXPOSE 8000
USER node
CMD ["supergateway", "--stdio", "desktop-commander", "--outputTransport", "streamableHttp", "--stateful", "--port", "8000", "--host", "0.0.0.0"]
