"""Configure the OpenGL rendering backend for MuJoCo.

The dm_control rendering system selects a backend based on the
``MUJOCO_GL`` environment variable. This module provides a helper
to set it programmatically before any rendering context is created.
"""

import logging
import os

logger = logging.getLogger(__name__)

_VALID_BACKENDS = {"glfw", "egl", "osmesa", "disabled"}


def setup_rendering(backend: str | None = None) -> str:
    """Configure the OpenGL rendering backend.

    Args:
        backend: One of ``'glfw'``, ``'egl'``, ``'osmesa'``, or ``None``
            for auto-detection. ``'disabled'`` turns off rendering entirely.

    Returns:
        The name of the backend that was configured.

    Raises:
        ValueError: If *backend* is not a recognised value.
    """
    if backend is None:
        existing = os.environ.get("MUJOCO_GL")
        if existing:
            logger.info("Using existing MUJOCO_GL=%s", existing)
            return existing
        logger.info("MUJOCO_GL not set; dm_control will auto-detect backend")
        return "auto"

    if backend not in _VALID_BACKENDS:
        raise ValueError(
            f"Unknown rendering backend {backend!r}. "
            f"Valid options: {sorted(_VALID_BACKENDS)}"
        )

    os.environ["MUJOCO_GL"] = backend
    logger.info("Set MUJOCO_GL=%s", backend)
    return backend
