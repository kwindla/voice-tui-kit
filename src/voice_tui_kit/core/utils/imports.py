from __future__ import annotations

"""Skeleton import helper to load a bot module from path or module name."""

import importlib
import importlib.util
import os
import sys
from types import ModuleType


def import_bot_module(path_or_module: str) -> ModuleType:
    if os.path.exists(path_or_module) and path_or_module.endswith(".py"):
        spec = importlib.util.spec_from_file_location("bot_module", path_or_module)
        if spec is None or spec.loader is None:
            raise RuntimeError(f"Unable to import bot file: {path_or_module}")
        mod = importlib.util.module_from_spec(spec)
        sys.modules["bot_module"] = mod
        spec.loader.exec_module(mod)  # type: ignore[attr-defined]
        return mod
    return importlib.import_module(path_or_module)

