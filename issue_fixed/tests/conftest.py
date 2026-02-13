"""
Pytest configuration / hooks.

We patch pydantic v1 to work with Python 3.14's lazy annotations (PEP 649) by
populating `__annotations__` from the runtime-provided `__annotate_func__` that
Python places into the class namespace during class creation.

This must run before importing FastAPI or any pydantic BaseModel subclasses.
"""
from __future__ import annotations

import types
from typing import Any


def patch_pydantic_for_pep649() -> None:
    try:
        import pydantic.main  # type: ignore
    except Exception:
        return

    if getattr(pydantic.main.ModelMetaclass, "__pydantic_pep649_patched__", False):
        return

    orig_new = pydantic.main.ModelMetaclass.__new__

    def patched_new(mcs: type, name: str, bases: tuple[type, ...], namespace: dict[str, Any], **kwargs: Any):
        anns = namespace.get("__annotations__")
        if not isinstance(anns, dict):
            func = namespace.get("__annotate_func__")
            if func:
                try:
                    resolved = func(0)
                    if isinstance(resolved, types.MappingProxyType):
                        resolved = dict(resolved)
                    namespace["__annotations__"] = resolved
                except Exception:
                    namespace["__annotations__"] = {}
            else:
                # Fallback: create empty annotations dict to avoid ConfigError
                namespace["__annotations__"] = {}
        return orig_new(mcs, name, bases, namespace, **kwargs)

    pydantic.main.ModelMetaclass.__new__ = patched_new  # type: ignore[assignment]
    setattr(pydantic.main.ModelMetaclass, "__pydantic_pep649_patched__", True)


# Apply patch at import time
patch_pydantic_for_pep649()
