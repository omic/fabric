"""MCP tool names from before the rename to fabricdb.

Tools are now `fabric_*`. For one release a call to the old `attest_*` name is answered by the
tool it was renamed to. The old names are answered, not listed: listing them would double every
client's tool list. Clients still configured with `attest_*` keep working until they move.
"""
from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

PREFIX = "fabric_"
LEGACY_PREFIX = "attest_"


def canonical_tool_name(name: str) -> str:
    """`attest_recall` -> `fabric_recall`; any other name is returned unchanged."""
    return PREFIX + name[len(LEGACY_PREFIX):] if name.startswith(LEGACY_PREFIX) else name


def answer_legacy_names(mcp):
    """Let `mcp` answer a call to an old `attest_*` name with the `fabric_*` tool it became.

    Wraps the tool manager's lookup, so it holds for tools registered later too. A name that is
    itself registered is answered by its own tool first.
    """
    manager = mcp._tool_manager
    if getattr(manager.get_tool, "__answers_legacy_names__", False):
        return mcp
    lookup = manager.get_tool

    def get_tool(name: str):
        tool = lookup(name)
        if tool is None and name.startswith(LEGACY_PREFIX):
            tool = lookup(canonical_tool_name(name))
            if tool is not None:
                logger.warning("MCP tool %s is deprecated; call %s", name, tool.name)
        return tool

    get_tool.__answers_legacy_names__ = True
    manager.get_tool = get_tool
    return mcp
