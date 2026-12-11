"""Write a complete file before replacing its previous version."""
from __future__ import annotations

import os
from pathlib import Path
import tempfile
from typing import Callable


def atomic_write_bytes(path: str | Path, payload: bytes, *,
                       validate_existing: Callable[[bytes], object] | None = None) -> None:
    """Sync a sibling temporary file, then replace ``path`` atomically.

    A failed write or replace leaves an existing destination unchanged.
    The temporary file is removed on every failure path.
    """
    path = Path(path)
    if validate_existing is not None and path.exists():
        # A refused existing document belongs to the user.  Keep it
        # byte-exact and report the parser's named refusal to the caller.
        validate_existing(path.read_bytes())
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor, temporary = tempfile.mkstemp(
        prefix=path.name + ".", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(descriptor, "wb") as stream:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)
