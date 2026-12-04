"""Deprecated: `attestdb` is now `fabricdb`. This name is kept for one release.

Every `attestdb` and `attestdb.<module>` import resolves to the SAME module object as its
`fabricdb` counterpart (not a copy), so classes compare equal, isinstance checks hold and objects
pickled under the old module paths load. Modules renamed with the package (`attest_db` ->
`fabric_db`) are mapped too.
"""
from __future__ import annotations

import importlib
import importlib.abc
import importlib.util
import sys
import warnings

OLD = "attestdb"
NEW = "fabricdb"
#: Modules whose own names changed with the package, by their old last segment.
RENAMED_MODULES = {"attest_db": "fabric_db"}


def new_name(name: str) -> str:
    """The `fabricdb` module an `attestdb` module name now refers to."""
    parts = [NEW] + name.split(".")[1:]
    return ".".join(RENAMED_MODULES.get(p, p) if i else p for i, p in enumerate(parts))


class _Alias(importlib.abc.MetaPathFinder, importlib.abc.Loader):
    def find_spec(self, fullname, path=None, target=None):
        if not fullname.startswith(OLD + "."):
            return None
        return importlib.util.spec_from_loader(fullname, self)

    def create_module(self, spec):
        return importlib.import_module(new_name(spec.name))

    def exec_module(self, module):
        pass


if not any(isinstance(f, _Alias) and getattr(f, "old", None) == OLD for f in sys.meta_path):
    _finder = _Alias()
    _finder.old = OLD
    sys.meta_path.insert(0, _finder)

warnings.warn(
    f"`{OLD}` is renamed `{NEW}`; import `{NEW}` instead. The old name will be removed in the "
    "next release.",
    DeprecationWarning,
    stacklevel=2,
)
sys.modules[OLD] = importlib.import_module(NEW)
