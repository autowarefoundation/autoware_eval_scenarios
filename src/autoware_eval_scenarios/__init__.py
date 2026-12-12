"""Reusable evaluation scenarios for Autoware planners.

Installed beside autoware-carla-scenario, it adds to the ``scenario`` runner:

- ``scenario=planning/<name>``: concrete scenarios built on the framework's own scenario
  classes, with the evaluation conditions every planner is held to;
- ``map=eval_nishishinjuku``: the maps they run on, shipped in this wheel;
- ``+planning_test=default``: how a planning scenario test runs them (mini-carla, the ego
  handed to the planner under test in the runner's own process).

A planner's own test (autoware_testing's add_planning_scenario_test) names the scenario and
brings the planner; nothing here depends on ROS 2 or on Autoware.
"""

from __future__ import annotations

from importlib.resources import files
from pathlib import Path

__all__ = ["CONF_DIR", "data_path", "register"]

CONF_DIR = Path(__file__).resolve().parent / "conf"


def data_path(relative: str) -> str:
    """The absolute path of a file shipped in this package (``maps/<map>/<file>``)."""
    return str(files(__name__).joinpath(relative))


def register() -> None:
    """Called by the framework through the ``autoware_carla_scenario.scenarios`` entry point."""
    from autoware_carla_scenario import register_conf_dir
    from omegaconf import OmegaConf

    # ${eval_scenarios_data:maps/nishishinjuku/map.xodr} in this package's configs.
    if not OmegaConf.has_resolver("eval_scenarios_data"):
        OmegaConf.register_new_resolver("eval_scenarios_data", data_path)
    register_conf_dir(CONF_DIR)
