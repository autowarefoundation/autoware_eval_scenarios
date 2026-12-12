"""The package's scenarios compose with the framework's configs (no simulator)."""

from pathlib import Path

import pytest

import autoware_eval_scenarios

SCENARIOS = sorted(
    p.relative_to(autoware_eval_scenarios.CONF_DIR / "scenario").with_suffix("").as_posix()
    for p in (autoware_eval_scenarios.CONF_DIR / "scenario").rglob("*.yaml")
)


def test_shipped_map_files_exist():
    for name in ("map.xodr", "lanelet2_map.osm"):
        assert Path(autoware_eval_scenarios.data_path(f"maps/nishishinjuku/{name}")).is_file()


@pytest.mark.parametrize("scenario", SCENARIOS)
def test_scenario_composes(scenario):
    from autoware_carla_scenario.examples.run import _compose_config
    from autoware_carla_scenario.registry import load_scenario_plugins
    from omegaconf import OmegaConf

    load_scenario_plugins()
    cfg = _compose_config(scenario, ["map=eval_nishishinjuku", "+planning_test=default"])
    resolved = OmegaConf.to_container(cfg, resolve=True)
    assert Path(resolved["map"]["xodr_path"]).is_file()
    assert Path(resolved["map"]["lanelet2_path"]).is_file()
    assert resolved["server"]["backend"] == "mini_carla"
    assert resolved["driver"]["transport"] == "direct"
