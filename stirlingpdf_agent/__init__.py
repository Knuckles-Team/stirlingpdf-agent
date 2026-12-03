#!/usr/bin/env python

from scion_sdk.connector import Connector

from stirlingpdf_agent.api_client import StirlingPdfApi
from stirlingpdf_agent.auth import get_client

#: Operations the SDK refuses to serve unless they declare the owner-approval
#: flag (SCION-SCM-R003.3): every non-read method whose name holds the
#: ``merge`` token.
OWNER_APPROVAL_OPERATIONS: tuple[str, ...] = ("merge_pdfs",)

connector = Connector(
    verbose_targets=(
        {
            "client_cls": StirlingPdfApi,
            "get_client": get_client,
            "manifest": [
                {"method": method, "owner_approval_required": True}
                for method in OWNER_APPROVAL_OPERATIONS
            ],
        },
    ),
    tools="stirlingpdf_agent.mcp_server",
    instructions="Stirling PDF Agent MCP Server",
)
