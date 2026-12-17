"""What Stirlingpdf provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.

The ``PROFILE`` block is what the README and the connector page are rendered from.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    CapabilityClaim,
    ConnectorDeclaration,
)
from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence="Merge, split, rotate, compress, sanitize and password-protect PDF files through a Stirling PDF server.",
    asks=(
        "Merge these three PDFs into one, in this order.",
        "Split this contract after pages 3 and 7 and give me the parts.",
        "Remove the password from this PDF and strip its metadata and embedded scripts.",
    ),
    example=ProfileExample(
        tool="stirlingpdf_get_status",
        arguments={},
        text="Returns the Stirling PDF server's status and version; no document is touched.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="Organise pages",
            can_do="Merge several PDFs, split one after chosen pages, or rotate every page.",
            tools=("stirlingpdf_merge_pdfs", "stirlingpdf_split_pdf", "stirlingpdf_rotate_pdf"),
        ),
        ProfilePurpose(
            purpose="Shrink and clean",
            can_do="Compress a PDF, or strip scripts, embedded files, metadata and links from it.",
            tools=("stirlingpdf_compress_pdf", "stirlingpdf_sanitize_pdf"),
        ),
        ProfilePurpose(
            purpose="Passwords",
            can_do="Encrypt a PDF with a password, or remove the password from an encrypted one.",
            tools=("stirlingpdf_add_*", "stirlingpdf_remove_*"),
        ),
        ProfilePurpose(
            purpose="Server and knowledge graph",
            can_do="Check the server status and version, and load the available PDF actions into the knowledge graph.",
            tools=("stirlingpdf_get_status", "stirlingpdf_ingest_tools"),
        ),
    ),
    settings=(
        ProfileSetting(
            name="STIRLINGPDF_URL",
            required=True,
            meaning="Base address of your Stirling PDF server.",
            example="https://pdf.example.com",
        ),
        ProfileSetting(
            name="STIRLINGPDF_API_KEY",
            required=False,
            meaning="API key for a server that requires one (STIRLINGPDF_TOKEN is read as well).",
            example="your-api-key",
        ),
        ProfileSetting(
            name="STIRLINGPDF_MAX_FILE_BYTES",
            required=False,
            meaning="Largest document accepted, in bytes (25 MiB by default).",
        ),
    ),
)

DECLARATION = ConnectorDeclaration(
    title="Stirlingpdf",
    profile=PROFILE,
    capabilities=(
        CapabilityClaim(id="docs", tool="stirlingpdf_split_pdf"),
    ),
)
