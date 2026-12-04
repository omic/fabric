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
import os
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
        # This package's own modules (the old commands) load from here, not from fabricdb.
        own = os.path.join(os.path.dirname(__file__), fullname[len(OLD) + 1:] + ".py")
        if os.path.isfile(own):
            return importlib.util.spec_from_file_location(fullname, own)
        target = importlib.util.find_spec(new_name(fullname))
        if target is None:
            return None
        # origin: `python -m` sets sys.argv[0] from it, which argparse names the program by.
        return importlib.util.spec_from_loader(fullname, self, origin=target.origin)

    def create_module(self, spec):
        return importlib.import_module(new_name(spec.name))

    def exec_module(self, module):
        pass

    # `python -m attestdb.<module>` (written into client configs by 0.2) runs the fabricdb module.
    def _target(self, fullname):
        return importlib.util.find_spec(new_name(fullname))

    def is_package(self, fullname):
        return self._target(fullname).submodule_search_locations is not None

    def get_code(self, fullname):
        spec = self._target(fullname)
        return spec.loader.get_code(spec.name)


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
