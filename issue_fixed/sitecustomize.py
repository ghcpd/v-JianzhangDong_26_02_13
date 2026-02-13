"""
Runtime compatibility patches for Python 3.14+ (PEP 649) with pydantic v1.

Python 3.14 introduces lazy annotations (PEP 649). In this mode, during class
creation the namespace contains `__annotate_func__` and `__annotations__` is
set to None. Pydantic v1 expects a real annotations dict at class creation time
and fails with `ConfigError: unable to infer type for attribute ...`.

Placing this file as `sitecustomize.py` ensures it is imported automatically
on interpreter startup (including pytest, FastAPI imports, etc.).
"""
from __future__ import annotations

import sys
from types import MappingProxyType
from typing import Any

# Guard to avoid repeated patching
_PATCH_ATTR = "__pydantic_pep649_patched__"


def _patch_pydantic_pep649() -> None:
    try:
        import pydantic.main  # type: ignore
    except Exception:
        return

    if getattr(pydantic.main.ModelMetaclass, _PATCH_ATTR, False):
        return

    orig_new = pydantic.main.ModelMetaclass.__new__

    def patched_new(mcs: type, name: str, bases: tuple[type, ...], namespace: dict[str, Any], **kwargs: Any):
        # Only patch when __annotations__ is explicitly None (PEP 649 lazy annotations)
        anns = namespace.get("__annotations__", "__missing__")
        if anns is None:
            func = namespace.get("__annotate_func__")
            if func:
                try:
                    # format codes 0,1,2 return a dict of evaluated annotations
                    resolved = func(0)
                    # Ensure it's a mutable dict for pydantic to consume
                    if isinstance(resolved, MappingProxyType):
                        resolved = dict(resolved)
                    namespace["__annotations__"] = resolved
                except Exception:
                    # If anything goes wrong, fall back to empty dict to prevent ConfigError
                    namespace["__annotations__"] = {}
        return orig_new(mcs, name, bases, namespace, **kwargs)

    setattr(pydantic.main.ModelMetaclass, _PATCH_ATTR, True)
    pydantic.main.ModelMetaclass.__new__ = patched_new  # type: ignore[assignment]


# Apply patch eagerly
_patch_pydantic_pep649()
