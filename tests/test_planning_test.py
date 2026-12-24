"""The scenario composes as a planner test runs it (no simulator).

Written by hand, beside the export's own tests: ``scenario-document upgrade``
replaces only the files the export generates.
"""

from __future__ import annotations

import pytest

import stop_sign_scenario


# The export's own map group, or the framework's, as autoware_testing names it.
@pytest.mark.parametrize("map_group", ["stop_sign_map", "town10hd_opt"])
def test_the_scenario_composes_with_the_planning_test(map_group: str) -> None:
    from autoware_carla_scenario.examples.run import _compose_config
    from autoware_carla_scenario.registry import load_scenario_plugins

    load_scenario_plugins()
    cfg = _compose_config("stop_sign", [f"map={map_group}", "+planning_test=default"])
    assert cfg.map.name == "Town10HD_Opt"
    assert "AutowareFoundation/carla-ue5-maps" in cfg.map.source
    assert cfg.server.backend == "mini_carla"
    assert cfg.ego.entity == "carla_driver"
    assert cfg.driver.transport == "direct"
    assert cfg.driver.route_horizon_m == 70.0
    assert cfg.ego.spawn_lanelet_id == 3095
    assert cfg.ego.goal_lanelet_id == 2924
    # The run's own check: the map is the one the document names.
    from autoware_carla_scenario.authoring.hydra_config import scenario_map_refusal

    assert scenario_map_refusal(cfg) is None


def test_the_sweep_is_the_two_starts_at_the_two_speeds() -> None:
    from autoware_carla_scenario.examples.run import _compose_config
    from autoware_carla_scenario.registry import load_scenario_plugins

    load_scenario_plugins()
    cfg = _compose_config("stop_sign", ["map=stop_sign_map", "+planning_test=default"])
    constraints = cfg.sweep.constraints
    assert list(constraints["scenario.params.initial_speed_kmh"][0]["values"]) == [
        0.0,
        15.0,
    ]
    assert list(constraints["scenario.params.spawn_s"][0]["values"]) == [29.0, 39.0]


def test_the_package_ships_no_map_files() -> None:
    root = stop_sign_scenario.PACKAGE_DIR
    assert not list(root.rglob("*.osm")) and not list(root.rglob("*.xodr"))
