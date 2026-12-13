# autoware_eval_scenarios

Reusable evaluation scenarios for Autoware planners, packaged for
[autoware_carla_scenario](https://github.com/autowarefoundation/autoware_carla_scenario).
Autoware's planner packages run them in closed loop through `autoware_testing`'s
`add_planning_scenario_test()` (autoware_core, `testing/autoware_testing`).

The package carries no code beyond its registration: scenarios are configs of the framework's
own scenario classes, and the framework's runner, simulator backends, trajectory follower and
evaluators do the rest. It plugs in through the framework's scenario-plugin entry point
(`autoware_carla_scenario.scenarios`), so installing it is enough.

## Contents

| Config                         | What                                                                                                                             |
| ------------------------------ | -------------------------------------------------------------------------------------------------------------------------------- |
| `map=eval_nishishinjuku`       | The nishishinjuku map (Lanelet2 + OpenDRIVE), shipped in the package                                                              |
| `scenario=planning/stop_sign`  | Stop at a stop line (lanelet 285), then pull away: passes when the ego stops at the line and reaches 0.83 m/s afterwards in 20 s |
| `scenario=planning/stop_sign_sweep` | `stop_sign` over a grid, initial speed (0, 15 km/h) x start (25, 15 m before the line): run with `--multirun 'scenario=planning/stop_sign_sweep*'`, one case per combination, in one process |
| `+planning_test=default`       | What a planner test runs on: mini-carla, the ego as a `carla_driver` with an in-process (`direct`) policy, no cameras, the `time_indexed` follower |

The map files are those of autoware_carla_scenario's `data/` (the OpenDRIVE one generated with
autoware_lanelet2_to_opendrive v2.63.8, `map=nishishinjuku target=carla`).

## Install

The scenarios run in the scenario environment, a pipx-managed venv on the ROS Python (so the
planners' `rclpy` and message packages are importable there):

```bash
pipx install --python "$(command -v python3)" --system-site-packages autoware-carla-scenario
pipx inject autoware-carla-scenario autoware-eval-scenarios
```

## Run

From a planner package (`CMakeLists.txt`, `if(BUILD_TESTING)`):

```cmake
add_planning_scenario_test(planning_scenario_stop_sign
  POLICY stop_line_pipeline:driver
  SCENARIO planning/stop_sign
  MAP eval_nishishinjuku
)
```

By hand, with a policy module on `PYTHONPATH`:

```bash
python3 -m autoware_testing.planning.scenario_test --name stop_sign \
  --policy stop_line_pipeline:driver --pythonpath <dir> --output-dir out -- \
  scenario=planning/stop_sign map=eval_nishishinjuku
```

or the framework's runner directly, with any driver policy:

```bash
<venv>/bin/python -m autoware_carla_scenario.examples.run \
  scenario=planning/stop_sign map=eval_nishishinjuku +planning_test=default \
  driver.policy=<module>:<factory>
```

## Develop

```bash
uv sync
uv run pytest
```

The tests check that every scenario composes with the map and the planning-test defaults.

## License

Apache-2.0
