# Stirling PDF

Connects to Stirling PDF to merge, split, rotate, compress and sanitize files, and to add watermarks or passwords.

**Ask your agent**

- Can you merge these three PDFs into one file?
- How large is the file after compression?
- Which pages should I split the document on?

**Use it through Arbora.** Connect your assistant once with `arbora plugin install --harness <your harness>`,
then ask in plain words, or look for its tools with `find(intent="Stirling PDF tools")`. [How to use Arbora](/use/).

**Install it on its own**

```
pip install stirlingpdf-agent
```

**What needs your approval.** Anything that changes data asks first, for example `stirlingpdf_add_password`, `stirlingpdf_add_watermark`, `stirlingpdf_compress_pdf`, `stirlingpdf_merge_pdfs`.

## Overview

`stirlingpdf-agent` wraps the [Stirling PDF](https://www.stirlingpdf.com/) REST API
with typed MCP tools and an optional Pydantic-AI agent server. It provides:

- **`StirlingPdfApi`** — a `requests`-based REST client over the Stirling PDF
  `/api/v1` surface, configured from the environment via `get_client()`.
- **An action-routed MCP tool** — a single `pdf_action` dispatcher that invokes any
  supported operation (for example, `add_watermark`) on the connected Stirling PDF
  service.
- **An A2A agent server** — a Pydantic-AI agent (console script `stirlingpdf-agent`)
  that drives the MCP tools for multi-step workflows.

The connector remains inactive when credentials are absent, degrading safely until a
Stirling PDF service is configured.

## Explore the documentation

<div class="grid cards" markdown>

- :material-rocket-start: **[Installation](installation.md)** — pip, source, extras, and the prebuilt Docker image.
- :material-server-network: **[Deployment](deployment.md)** — run the MCP and agent servers, Docker Compose, Caddy + Technitium.
- :material-console: **[Usage](usage.md)** — the MCP tool surface, the `StirlingPdfApi` client, and the CLI.
- :material-database-cog: **[Backing Platform](platform.md)** — deploy Stirling PDF with Docker.
- :material-sitemap: **[Architecture](overview.md)** — the agent-package pattern and tool routing.
- :material-tag-multiple: **[Concepts](concepts.md)** — the `CONCEPT:STIRLINGPDF-*` registry.

</div>

## Quick start

```bash
pip install stirlingpdf-agent
stirlingpdf-mcp                       # stdio MCP server (default transport)
```

Connect it to a Stirling PDF service:

```bash
export STIRLINGPDF_URL=<configured-endpoint>
export STIRLINGPDF_API_KEY=your_token
stirlingpdf-mcp --transport streamable-http --host 0.0.0.0 --port 8000
```

See **[Installation](installation.md)** and **[Deployment](deployment.md)** for the
full matrix (PyPI extras, Docker image, all transports, the agent server, reverse
proxy, DNS).

## Spec delivery

The [spec delivery dashboard](spec-delivery/) reports the generated delivery
status for this connector.
