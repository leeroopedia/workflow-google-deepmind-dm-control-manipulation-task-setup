"""Load and validate YAML configuration files."""

import logging
from pathlib import Path
from typing import Any, Dict

import yaml

logger = logging.getLogger(__name__)

_DEFAULTS: Dict[str, Any] = {
    "task": {"name": "reach_site_features", "seed": None},
    "episode": {"time_limit": 10.0, "num_episodes": 5},
    "rendering": {"backend": None, "camera": {"height": 240, "width": 320, "camera_id": "front_close"}},
    "logging": {"level": "INFO"},
}


def _deep_merge(base: dict, override: dict) -> dict:
    """Recursively merge *override* into *base*, returning a new dict."""
    merged = dict(base)
    for key, value in override.items():
        if key in merged and isinstance(merged[key], dict) and isinstance(value, dict):
            merged[key] = _deep_merge(merged[key], value)
        else:
            merged[key] = value
    return merged


def load_config(path: str | Path | None = None) -> Dict[str, Any]:
    """Load configuration from a YAML file, merged with defaults.

    Args:
        path: Path to a YAML config file. If ``None``, returns defaults.

    Returns:
        Configuration dictionary.
    """
    if path is None:
        logger.info("No config file specified, using defaults")
        return dict(_DEFAULTS)

    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Config file not found: {path}")

    logger.info("Loading config from %s", path)
    with open(path) as f:
        user_config = yaml.safe_load(f) or {}

    return _deep_merge(_DEFAULTS, user_config)
