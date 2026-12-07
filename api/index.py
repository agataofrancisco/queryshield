"""Entry point ASGI do QueryShield para Vercel."""

from __future__ import annotations

from backend.app.main import app as _app


async def app(scope, receive, send):
    """Remove o prefixo /api que a Vercel envia para a Function."""
    if scope.get("type") == "http" and scope.get("path", "").startswith("/api"):
        scope = dict(scope)
        scope["path"] = scope["path"][4:] or "/"
        scope["raw_path"] = scope["path"].encode()
    await _app(scope, receive, send)


__all__ = ["app"]
