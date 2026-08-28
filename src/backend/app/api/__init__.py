"""FastAPI boundary: routing, request/response binding, and the error envelope.

Route groups for Auth, Settings, Files, Search, and Feedback belong to T02-T07. This
package must never contain domain workflow internals (``docs/specs/css.md``
``PK-BE-001``).
"""

from app.api.router import api_router

__all__ = ["api_router"]
