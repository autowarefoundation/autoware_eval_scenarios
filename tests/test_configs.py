"""The package's scenarios compose with the framework's configs (no simulator)."""

import pytest

import autoware_eval_scenarios

SCENARIOS = sorted(
    p.relative_to(autoware_eval_scenarios.CONF_DIR / "scenario").with_suffix("").as_posix()
    for p in (autoware_eval_scenarios.CONF_DIR / "scenario").rglob("*.yaml")
)


def test_the_package_ships_no_map():
    assert not (autoware_eval_scenarios.CONF_DIR.parent / "maps").exists()
    assert not (autoware_eval_scenarios.CONF_DIR / "map").exists()


@pytest.mark.parametrize("scenario", SCENARIOS)
def test_scenario_composes(scenario):
    from autoware_carla_scenario.examples.run import _compose_config
    from autoware_carla_scenario.registry import load_scenario_plugins

    load_scenario_plugins()
    cfg = _compose_config(scenario, ["map=town10hd_opt", "+planning_test=default"])
    assert cfg.map.name == "Town10HD_Opt"
    assert "AutowareFoundation/carla-ue5-maps" in cfg.map.source
    assert cfg.server.backend == "mini_carla"
    assert cfg.driver.transport == "direct"
    # The scenario's route length wins over the planning test's defaults.
    assert cfg.driver.route_horizon_m < 100.0
