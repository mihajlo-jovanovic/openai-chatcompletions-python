from __future__ import annotations

from typing import Any
from typing_extensions import override

from ._proxy import LazyProxy


class ResourcesProxy(LazyProxy[Any]):
    """A proxy for the `openai_chatcompletions.resources` module.

    This is used so that we can lazily import `openai_chatcompletions.resources` only when
    needed *and* so that users can just import `openai_chatcompletions` and reference `openai_chatcompletions.resources`
    """

    @override
    def __load__(self) -> Any:
        import importlib

        mod = importlib.import_module("openai_chatcompletions.resources")
        return mod


resources = ResourcesProxy().__as_proxied__()
