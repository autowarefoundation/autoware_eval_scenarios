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

| Config                              | What |
| ----------------------------------- | ---- |
| `scenario=planning/stop_sign`       | On Town10HD_Opt: stop at a stop sign's line (end of lanelet 3095), then pull away straight across the junction: passes when the ego stops at the line and reaches 0.83 m/s afterwards in 20 s |
| `scenario=planning/stop_sign_sweep` | `stop_sign` over a grid, initial speed (0, 15 km/h) x start (25, 15 m before the line): run with `--multirun 'scenario=planning/stop_sign_sweep*'`, one case per combination, in one process |
| `+planning_test=default`            | What a planner test runs on: mini-carla, the ego as a `carla_driver` with an in-process (`direct`) policy, no cameras, the `time_indexed` follower |

The package ships no map. Its scenarios run on the framework's own `map=town10hd_opt`: the
Town10HD_Opt Lanelet2 map published in
[AutowareFoundation/carla-ue5-maps](https://huggingface.co/datasets/AutowareFoundation/carla-ue5-maps)
(pinned to a commit, fetched into `~/autoware_data/maps` on first use), with the town's
OpenDRIVE, which mini-carla fetches from CARLA's content repository on first use
(`mini-carla --fetch-carla-maps Town10HD_Opt` ahead of time, for an offline machine).

A scenario sets how far the route the planner is given reaches (`driver.route_horizon_m`): it
is sent once, so it ends past the scenario's goal, and a long one would run round Town10's
ring road.

## Install

The scenarios run in the scenario environment, a pipx-managed venv on the ROS Python (so the
planners' `rclpy` and message packages are importable there):

```bash
pipx install --python "$(command -v python3)" --system-site-packages 'autoware-carla-scenario[map]'
pipx inject autoware-carla-scenario autoware-eval-scenarios
```

The `map` extra (roadgen) is only for a planner that reads the driver map set the run
converts from the world's OpenDRIVE (`driver.map_dir`); the other runs do not need it.

## Run

From a planner package (`CMakeLists.txt`, `if(BUILD_TESTING)`):

```cmake
add_planning_scenario_test(planning_scenario_stop_sign
  POLICY stop_line_pipeline:driver
  SCENARIO planning/stop_sign
  MAP town10hd_opt
)
```

By hand, with a policy module on `PYTHONPATH`:

```bash
python3 -m autoware_testing.planning.scenario_test --name stop_sign \
  --policy stop_line_pipeline:driver --pythonpath <dir> --output-dir out -- \
  scenario=planning/stop_sign map=town10hd_opt
```

or the framework's runner directly, with any driver policy:

```bash
<venv>/bin/python -m autoware_carla_scenario.examples.run \
  scenario=planning/stop_sign map=town10hd_opt +planning_test=default \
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
