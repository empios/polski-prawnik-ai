FROM python:3.12-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends git && rm -rf /var/lib/apt/lists/*

COPY plugins/polski-prawnik-ai /app/plugins/polski-prawnik-ai
COPY .prawnik-data /app/.prawnik-data
COPY LICENSE NOTICE THIRD_PARTY_LICENSES.md /app/

RUN pip install --no-cache-dir \
    "git+https://github.com/LK-Technology/prawnik-mcp.git" \
    "git+https://github.com/mhajder/pyekw.git" \
    "git+https://github.com/pawelkwaczynski/stillaw.git" \
    "git+https://github.com/apiotrowski-afk/krs-verify.git" \
    "git+https://github.com/boromat/polanon.git" \
    "git+https://github.com/PolskiAgentW/eli2md@v0.6.70" \
    uvicorn starlette && \
    pip install --no-cache-dir --no-deps "git+https://github.com/apiotrowski-afk/legal-cite-pl.git"

ENV PRAWNIK_MCP_DATA=/app/.prawnik-data
ENV PYTHONIOENCODING=utf-8
ENV PORT=8080

EXPOSE 8080

CMD ["python", "/app/plugins/polski-prawnik-ai/mcp-servers/polski_prawnik_mcp.py", "--http", "--host", "0.0.0.0", "--port", "8080"]
