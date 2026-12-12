FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim
WORKDIR /app
COPY pyproject.toml uv.lock* ./
COPY packages/pm_core/pyproject.toml packages/pm_core/pyproject.toml
COPY services/x402-mock services/x402-mock
RUN uv sync --package x402-mock --no-dev --frozen
EXPOSE 8402
CMD ["uv", "run", "--package", "x402-mock", "x402-mock"]
