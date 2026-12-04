"""The commands from before the rename to fabricdb. Each says once that it is renamed, then
runs the fabricdb command. Kept for one release."""
import importlib
import sys

RENAMED = {
    "attestdb": ("fabricdb", "fabricdb.__main__:main"),
    "attest": ("fabricdb", "fabricdb.__main__:main"),
    "attest-mcp": ("fabricdb-mcp", "fabricdb.mcp_install:main"),
    "attest-mcp-http": ("fabricdb-mcp-http", "fabricdb.mcp_server_http:main"),
    "attest-brain": ("fabricdb-brain", "fabricdb.brain:_cli_main"),
    "attest-manager": ("fabricdb-manager", "fabricdb.manager:_cli_main"),
}


def _run(old: str):
    new, target = RENAMED[old]
    print(f"`{old}` is renamed `{new}`; the old name will be removed in the next release.",
          file=sys.stderr)
    module, func = target.split(":")
    return getattr(importlib.import_module(module), func)()


def attestdb(): return _run("attestdb")
def attest(): return _run("attest")
def attest_mcp(): return _run("attest-mcp")
def attest_mcp_http(): return _run("attest-mcp-http")
def attest_brain(): return _run("attest-brain")
def attest_manager(): return _run("attest-manager")
