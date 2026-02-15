"""Inspect robot configuration from a loaded manipulation environment.

Extracts and reports details about the Jaco arm and hand: actuator
layout, joint ranges, action and observation specs, and tool-center-point
information.
"""

import logging
from collections import OrderedDict
from typing import Any, Dict

import dm_env
import numpy as np

logger = logging.getLogger(__name__)


def inspect_robot(env: dm_env.Environment) -> Dict[str, Any]:
    """Inspect the robot configuration of a manipulation environment.

    Args:
        env: A loaded ``composer.Environment`` from the manipulation suite.

    Returns:
        Dictionary containing:
          - ``action_spec``: Action spec details (shape, dtype, bounds).
          - ``observation_spec``: Observation spec summary.
          - ``action_shape``: Tuple of the action array shape.
          - ``obs_keys``: List of observation key names.
    """
    action_spec = env.action_spec()
    obs_spec: OrderedDict = env.observation_spec()

    info: Dict[str, Any] = {
        "action_spec": {
            "shape": action_spec.shape,
            "dtype": str(action_spec.dtype),
            "minimum": action_spec.minimum.tolist(),
            "maximum": action_spec.maximum.tolist(),
        },
        "action_shape": action_spec.shape,
        "obs_keys": list(obs_spec.keys()),
        "observation_spec": {},
    }

    for key, spec in obs_spec.items():
        info["observation_spec"][key] = {
            "shape": spec.shape,
            "dtype": str(spec.dtype),
        }

    logger.info("Action space: shape=%s, dtype=%s", action_spec.shape,
                action_spec.dtype)
    logger.info("Action bounds: min=%s, max=%s",
                np.round(action_spec.minimum, 3),
                np.round(action_spec.maximum, 3))
    logger.info("Observation keys (%d): %s", len(info["obs_keys"]),
                info["obs_keys"])
    return info
