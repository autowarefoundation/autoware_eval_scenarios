"""The scenario composes as a planner test runs it, and its gate has cases to judge (no simulator).

Written by hand, beside the export's own tests: ``scenario-document upgrade``
replaces only the files the export generates.
"""

from __future__ import annotations

from pathlib import Path

import pytest

import logical_pedestrian_dart_out_scenario
from logical_pedestrian_dart_out_scenario.scenario import load_document

OVERLAY = Path("conf/planning_test/default.yaml")


# The export's own map group, or the framework's.
@pytest.mark.parametrize(
    "map_group", ["logical_pedestrian_dart_out_map", "town10hd_opt"]
)
def test_the_scenario_composes_with_the_planning_test(map_group: str) -> None:
    from autoware_carla_scenario.authoring.hydra_config import scenario_map_refusal
    from autoware_carla_scenario.examples.run import _compose_config
    from autoware_carla_scenario.registry import load_scenario_plugins

    load_scenario_plugins()
    cfg = _compose_config(
        "logical_pedestrian_dart_out", [f"map={map_group}", "+planning_test=default"]
    )
    assert cfg.map.name == "Town10HD_Opt"
    assert cfg.server.backend == "mini_carla"
    assert cfg.ego.entity == "carla_driver"
    assert cfg.driver.transport == "direct"
    # The run's own check: the map is the one the document names.
    assert scenario_map_refusal(cfg) is None


def test_the_gate_wants_every_case_run_and_passed() -> None:
    document = load_document()
    assert document.route is not None
    assert document.gate is not None
    assert document.gate.min_case_coverage == 1.0
    assert document.gate.min_success_rate == 1.0


def test_the_planning_test_is_the_one_of_the_logical_stop_sign_scenario() -> None:
    """Hydra reads one of the two where both packages are installed."""
    package = "logical_stop_sign_scenario/src/logical_stop_sign_scenario"
    other = Path(__file__).parents[2] / package / OVERLAY
    own = logical_pedestrian_dart_out_scenario.PACKAGE_DIR / OVERLAY
    assert own.read_text(encoding="utf-8") == other.read_text(encoding="utf-8")


def test_the_package_ships_no_map_files() -> None:
    root = logical_pedestrian_dart_out_scenario.PACKAGE_DIR
    assert not list(root.rglob("*.osm")) and not list(root.rglob("*.xodr"))
