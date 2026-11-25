FROM node:18-alpine

RUN apk add --no-cache github-cli \
    && npm install --global "@sunwood-ai-labs/github-kanban-mcp-server@0.3.0" "supergateway@4.2.1"

WORKDIR /workspace
ENV HOME=/tmp/home
EXPOSE 8000
USER node
CMD ["supergateway", "--stdio", "github-kanban-mcp-server", "--outputTransport", "streamableHttp", "--stateful", "--port", "8000", "--host", "0.0.0.0"]
