# Stirlingpdf

[Pages](https://knuckles-team.github.io/stirlingpdf-agent/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=stirlingpdf-agent) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/stirlingpdf-agent)](https://pypi.org/project/stirlingpdf-agent/) [![License](https://img.shields.io/pypi/l/stirlingpdf-agent)](LICENSE) [![CI](https://github.com/Knuckles-Team/stirlingpdf-agent/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/stirlingpdf-agent/actions/workflows/connector.yml)

Merge, split, rotate, compress, sanitize and password-protect PDF files through a Stirling PDF server.

## What you can ask

- Merge these three PDFs into one, in this order.
- Split this contract after pages 3 and 7 and give me the parts.
- Remove the password from this PDF and strip its metadata and embedded scripts.

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="Stirlingpdf tools")`. Arbora serves this connector as the fleet server `stirlingpdf-agent`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `stirlingpdf-agent`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install stirlingpdf-agent
STIRLINGPDF_URL=https://pdf.example.com stirlingpdf-agent --transport stdio
```

## Example

Returns the Stirling PDF server's status and version; no document is touched.

```python
act(
    op="fleet.call",
    params={
        "server": "stirlingpdf-agent",
        "tool": "stirlingpdf_get_status",
        "arguments": {},
    },
)
```

## Tools by purpose

10 tools; 1 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Organise pages | Merge several PDFs, split one after chosen pages, or rotate every page. | `stirlingpdf_merge_pdfs`, `stirlingpdf_rotate_pdf`, `stirlingpdf_split_pdf` |
| Shrink and clean | Compress a PDF, or strip scripts, embedded files, metadata and links from it. | `stirlingpdf_compress_pdf`, `stirlingpdf_sanitize_pdf` |
| Passwords | Encrypt a PDF with a password, or remove the password from an encrypted one. | `stirlingpdf_add_password`, `stirlingpdf_add_watermark`, `stirlingpdf_remove_password` |
| Server and knowledge graph | Check the server status and version, and load the available PDF actions into the knowledge graph. | `stirlingpdf_ingest_tools` |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `STIRLINGPDF_URL` | yes | Base address of your Stirling PDF server. |
| `STIRLINGPDF_API_KEY` | no | API key for a server that requires one (STIRLINGPDF_TOKEN is read as well). |
| `STIRLINGPDF_MAX_FILE_BYTES` | no | Largest document accepted, in bytes (25 MiB by default). |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).
