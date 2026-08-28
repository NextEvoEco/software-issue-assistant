"""Software Issue Assistant backend application package.

Layer order is enforced by ``src/backend/tests/test_layering.py`` and follows
``docs/specs/cas.md`` ``CAS-ARCH-003``::

    api -> services -> domain | adapters | persistence

``core`` holds cross-cutting configuration and may be imported by any layer.
"""

__all__ = ["__version__"]

__version__ = "0.1.0"
