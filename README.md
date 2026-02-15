# dm_control Manipulation Task Setup

> Load and run robotic manipulation tasks using DeepMind's dm_control suite with a Kinova Jaco arm performing reach, lift, place, and brick assembly objectives.

## Overview

### What is this?

This workflow provides a complete setup for running robotic manipulation benchmarks from the [dm_control](https://github.com/google-deepmind/dm_control) library. It covers discovering available tasks, loading environments, understanding the robot configuration, running episode loops, and visualizing results. The environments simulate a Kinova Jaco robotic arm performing tabletop manipulation in MuJoCo physics.

### Why use this?

The dm_control manipulation suite offers standardized benchmarks for evaluating robot manipulation algorithms, but the API surface is broad and the task discovery/configuration process involves multiple modules. This workflow consolidates the setup into a single, well-organized project with clear entry points, so you can go from zero to running episodes without reading through the entire dm_control codebase.

### When to use this?

Use this workflow when you need to:

- Evaluate reinforcement learning or control algorithms on manipulation benchmarks
- Prototype visuomotor policies with a physically realistic robot arm simulation
- Compare agent performance across standardized reaching, lifting, and placing tasks

**Example use cases:**

- Benchmarking a new RL algorithm on the `reach_site_features` and `lift_brick_features` tasks
- Training a vision-based policy using the `*_vision` task variants with 84x84 camera observations
- Inspecting the action/observation spaces before designing a neural network architecture
- Interactive debugging of a trained policy with the built-in viewer

---

## Quick Start

### Prerequisites

- Python 3.10+
- A working MuJoCo installation (bundled with `mujoco` pip package)
- For visualization: a display server and GLFW, or EGL for headless rendering

### Installation

```bash
git clone https://github.com/leeroopedia/workflow-google-deepmind-dm-control-manipulation-task-setup.git
cd workflow-google-deepmind-dm-control-manipulation-task-setup
pip install -r requirements.txt
```

### Basic Usage

```bash
# List all available manipulation tasks
python scripts/list_tasks.py

# Run 5 episodes of the reach task with a random policy
python scripts/run_task.py --task reach_site_features

# Inspect the action and observation spaces
python scripts/inspect_env.py --task lift_brick_features

# Launch interactive viewer (requires display)
python scripts/visualize.py --task reach_duplo_features
```

---

## Project Structure

```
workflow-google-deepmind-dm-control-manipulation-task-setup/
├── README.md
├── requirements.txt
├── .gitignore
├── config/
│   └── default.yaml             # Default task and rendering parameters
├── src/
│   ├── __init__.py
│   ├── tasks/                   # Task discovery and loading
│   │   ├── __init__.py
│   │   ├── registry.py          # Query the manipulation task registry
│   │   └── loader.py            # Load environments by name
│   ├── robot/                   # Robot inspection utilities
│   │   ├── __init__.py
│   │   └── inspector.py         # Extract action/obs specs from environment
│   ├── environment/             # Episode execution
│   │   ├── __init__.py
│   │   └── episode.py           # Run episodes with a policy
│   └── utils/                   # Configuration and rendering helpers
│       ├── __init__.py
│       ├── config.py            # YAML config loading
│       └── rendering.py         # OpenGL backend setup
├── scripts/                     # Entry points
│   ├── run_task.py              # Main: discover → load → run episodes
│   ├── list_tasks.py            # List available tasks and tags
│   ├── inspect_env.py           # Print action/observation specs
│   └── visualize.py             # Launch interactive viewer
└── tests/
    ├── __init__.py
    └── test_tasks.py            # Registry discovery tests
```

**Why this structure?** The manipulation workflow has distinct phases — task discovery, environment loading, robot inspection, and episode execution — each mapped to a separate subpackage under `src/`. Scripts in `scripts/` serve as thin entry points that compose these phases. This mirrors the typical robotics/RL project layout where environment setup, agent interaction, and visualization are separate concerns.

---

## Configuration

Configuration can be provided via a YAML file, command-line flags, or both (CLI flags override config values).

```bash
# Use the default config
python scripts/run_task.py --config config/default.yaml

# Override specific values
python scripts/run_task.py --config config/default.yaml --task lift_brick_features --episodes 20
```

### Key Parameters

| Parameter | Description | Default |
|-----------|-------------|---------|
| `task.name` | Registered task name | `reach_site_features` |
| `task.seed` | Random seed (null = random) | `null` |
| `episode.time_limit` | Episode duration in seconds | `10.0` |
| `episode.num_episodes` | Number of episodes to run | `5` |
| `rendering.backend` | OpenGL backend (`glfw`, `egl`, `osmesa`, null) | `null` (auto) |
| `logging.level` | Log verbosity | `INFO` |

---

## Detailed Usage

### Step-by-Step Guide

The workflow follows the dm_control manipulation pipeline:

**1. Discover available tasks**

```python
from src.tasks import list_all_tasks, list_tags, list_tasks_by_tag

# See all tasks
print(list_all_tasks())
# ['lift_brick_features', 'lift_brick_vision', 'reach_site_features', ...]

# Filter by tag
print(list_tasks_by_tag("easy"))
# ['reach_duplo_features', 'reach_duplo_vision', 'reach_site_features', ...]
```

Task names follow the pattern `{task_type}_{prop_type}_{observation_type}`:
- **Task types:** `reach`, `lift`, `place`, `reassemble`, `stack`
- **Prop types:** `site`, `duplo`, `brick`, `large_box`, `cradle`
- **Observation types:** `features` (proprioceptive), `vision` (camera images)

**2. Load an environment**

```python
from src.tasks import load_task

env = load_task("reach_site_features", seed=42)
```

**3. Inspect the robot**

```python
from src.robot import inspect_robot

info = inspect_robot(env)
# Action shape: (9,) — 6 arm joints + 3 finger actuators
# Observations include joint positions, velocities, torques, etc.
```

The Kinova Jaco arm has:
- 6 velocity-controlled arm joints (3 large: up to 30.5 N·m, 3 small: up to 6.8 N·m)
- 3 velocity-controlled finger actuators
- Torque sensors on each joint
- Tool center point (TCP) at the pinch site

**4. Run episodes**

```python
from src.environment import run_episodes

results = run_episodes(env, num_episodes=10)
for r in results:
    print(f"Steps: {r['num_steps']}, Reward: {r['total_reward']:.4f}")
```

**5. Visualize (optional)**

```bash
python scripts/visualize.py --task reach_site_features
```

### Available Tasks

| Task | Description | Difficulty |
|------|-------------|------------|
| `reach_site_*` | Move hand to a fixed target position | Easy |
| `reach_duplo_*` | Move hand to a Duplo brick target | Easy |
| `lift_brick_*` | Lift a Duplo brick above a height threshold | Medium |
| `lift_large_box_*` | Lift a large box above a height threshold | Medium |
| `place_brick_*` | Place a brick onto an elevated pedestal | Hard |
| `place_cradle_*` | Place a sphere into a cradle on a pedestal | Hard |
| `reassemble*` | Reassemble Duplo bricks in correct order | Hard |
| `stack*` | Stack Duplo bricks in sequence | Hard |

Each task has `_features` (proprioceptive observations) and `_vision` (84x84 camera) variants.

### Headless Rendering

For servers without a display, use the EGL or OSMesa backend:

```bash
# EGL (GPU accelerated, no display needed)
python scripts/run_task.py --rendering-backend egl --task reach_site_features

# OSMesa (software rendering, no GPU needed)
python scripts/run_task.py --rendering-backend osmesa --task reach_site_features
```

---

## Development

### Running Tests

```bash
pip install -r requirements.txt
python -m pytest tests/ -v
```

### Code Style

The project uses type hints on all public function signatures. Code follows standard Python conventions (PEP 8).

---

## References

- [dm_control repository](https://github.com/google-deepmind/dm_control) — Source implementation
- [dm_control manipulation module](https://github.com/google-deepmind/dm_control/tree/main/dm_control/manipulation) — Task definitions
- [MuJoCo documentation](https://mujoco.readthedocs.io/) — Physics engine reference
- [Tunyasuvunakool et al. (2020)](https://arxiv.org/abs/2006.12983) — dm_control software paper

---

## License

This workflow is provided under the Apache License 2.0, consistent with the dm_control source library.
