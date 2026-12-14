"""Reusable evaluation scenarios for Autoware planners.

Installed beside autoware-carla-scenario, it adds to the ``scenario`` runner:

- ``scenario=planning/<name>``: concrete scenarios built on the framework's own scenario
  classes, with the evaluation conditions every planner is held to;
- they run on the framework's own ``map=town10hd_opt`` (AutowareFoundation/carla-ue5-maps's
  Town10HD_Opt, fetched on first use): this package ships no map;
- ``+planning_test=default``: how a planning scenario test runs them (mini-carla, the ego
  handed to the planner under test in the runner's own process).

A planner's own test (autoware_testing's add_planning_scenario_test) names the scenario and
brings the planner; nothing here depends on ROS 2 or on Autoware.
"""

from __future__ import annotations

from pathlib import Path

__all__ = ["CONF_DIR", "register"]

CONF_DIR = Path(__file__).resolve().parent / "conf"


def register() -> None:
    """Called by the framework through the ``autoware_carla_scenario.scenarios`` entry point."""
    from autoware_carla_scenario import register_conf_dir

    register_conf_dir(CONF_DIR)
