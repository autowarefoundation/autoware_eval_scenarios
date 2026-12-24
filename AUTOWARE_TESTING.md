# Running the stop-sign scenario from autoware_testing

`README.md` is generated (`scenario-document export`, and rewritten by every
upgrade); this note is not. Autoware's planner packages run the scenario in
closed loop through `autoware_testing`'s `add_planning_scenario_test()`
(autoware_core, `testing/autoware_testing`).

## What is here

| Config                     | What |
| -------------------------- | ---- |
| `scenario=stop_sign`       | On Town10HD_Opt: stop at a stop sign's line (end of lanelet 3095), then pull away straight across the junction (lanelet 5164) to lanelet 2924. Passes once the ego has stopped with its front bumper within 5 m of the line for 0.3 s and then reached 3 km/h; fails after 25 s. Written as a ScenarioDocument, [`src/stop_sign_scenario/document.yaml`](src/stop_sign_scenario/document.yaml) |
| its sweep (`--multirun`)   | The same over a grid: initial speed 0 and 15 km/h, starting 25 m and 15 m before the line (`spawn_s` 29 and 39), one case per combination |
| `+planning_test=default`   | What a planner test runs on: mini-carla, the ego as a `carla_driver` with an in-process (`direct`) policy, no cameras, the `time_indexed` follower, and the route the planner is given (`driver.route_horizon_m: 70`) |

The map is not shipped: the document names Town10HD_Opt by `map.source`
(AutowareFoundation/carla-ue5-maps, pinned to a commit) and the run fetches it;
mini-carla fetches the town's OpenDRIVE from CARLA's content repository
(`mini-carla --fetch-carla-maps Town10HD_Opt` ahead of time, for an offline
machine). Run it with `map=stop_sign_map`, the package's own group, or the
framework's `map=town10hd_opt`, which names the same map.

## Install

```bash
pipx install --python "$(command -v python3)" --system-site-packages 'autoware-carla-scenario[map]'
pipx inject autoware-carla-scenario stop-sign-scenario
```

## Run

```cmake
add_planning_scenario_test(planning_scenario_stop_sign
  POLICY stop_line_pipeline:driver
  SCENARIO stop_sign
  MAP town10hd_opt
)
```

or the framework's runner directly, with any driver policy:

```bash
<venv>/bin/python -m autoware_carla_scenario.examples.run \
  scenario=stop_sign map=stop_sign_map +planning_test=default \
  driver.policy=<module>:<factory>
```

The sweep: add `--multirun`.

## Editing and upgrading

Edit `document.yaml` (in the Scenario Editor or by hand) and re-export, or let
`.github/workflows/upgrade-scenario-package.yml` open a pull request for each
new framework release; it replaces only the files the export generates. The
hand-written files -- this note, `src/stop_sign_scenario/conf/planning_test/`,
`tests/test_planning_test.py` and `.github/workflows/ci.yml` -- are kept.
