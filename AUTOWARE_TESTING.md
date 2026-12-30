# Running the scenarios from autoware_testing

Each package's own `README.md` is generated (`scenario-document export`, and
rewritten by every upgrade); this note is not. Autoware's planner packages run
the scenarios in closed loop through `autoware_testing`'s `add_planning_scenario_test()`
(autoware_core, `testing/autoware_testing`).

## What is here

### The stop sign

[`logical_stop_sign_scenario/`](logical_stop_sign_scenario) is a *logical* scenario: its document
([`document.yaml`](logical_stop_sign_scenario/src/logical_stop_sign_scenario/document.yaml)) describes
the road (a stop line no traffic light governs, then a junction) instead of naming lanelets, and
states a `gate`.

| Config                       | What |
| ---------------------------- | ---- |
| `scenario=logical_stop_sign` | Every route of the map that matches, from 15 m and 25 m before the end of the lane, at 0 and 15 km/h: 8 cases on Town10HD_Opt. A case passes once the ego has stood for 0.3 s with its front bumper within 5 m of the stop line, and is then 10 m past the end of the lane at 3 km/h or more; it fails after 25 s |
| its `gate`                   | Every case has run and passed, and the ego's lateral offset from the route spreads by at most 0.3 m (standard deviation across the runs) |
| `+planning_test=default`     | What a planner test runs on: mini-carla, the ego as a `carla_driver` with an in-process (`direct`) policy, no cameras, the `time_indexed` follower, and the route the planner is given (`driver.route_horizon_m: 70`) |

The map is not shipped: the document names Town10HD_Opt by `map.source`
(AutowareFoundation/carla-ue5-maps, pinned to a commit) and the run fetches it;
mini-carla fetches the town's OpenDRIVE from CARLA's content repository
(`mini-carla --fetch-carla-maps Town10HD_Opt` ahead of time, for an offline
machine). Run it with `map=logical_stop_sign_map`, the package's own group, or the
framework's `map=town10hd_opt`, which names the same map.

Run all of it as a batch and judge the gate:

```bash
<venv>/bin/python -m autoware_carla_scenario.examples.run --multirun \
  'scenario=logical_stop_sig[n]' map=logical_stop_sign_map +planning_test=default \
  driver.policy=<module>:<factory> hydra.sweep.dir=<dir>
<venv>/bin/scenario-gate <dir>
```

(A batch is what a pattern makes, so the name is written as one.)

### More logical scenarios

Each is a package of its own, written in the same way: a road described instead of named, a `gate`
that wants every case run and passed, and a copy of the `planning_test` overlay. Run one as above,
with its `scenario=` (its last letter in brackets) and its `map=<scenario>_map`.

| Package | Config | What |
| ------- | ------ | ---- |
| [`logical_cut_in_scenario/`](logical_cut_in_scenario) | `scenario=logical_cut_in` | A slower vehicle (20 km/h) in the lane on the ego's left changes into the ego's lane, so close that an ego which holds its 40 km/h hits it as the lane change ends. On every lane of at least 150 m with a lane on its left: 4 cases on Town10HD_Opt. A case passes once the vehicle has been in the ego's lane for 8 s and the ego has kept within 1 m/s of its speed for 2 s; it fails on a collision, on the ego leaving its lane, or after 25 s |
| [`logical_lead_vehicle_scenario/`](logical_lead_vehicle_scenario) | `scenario=logical_lead_vehicle` | A slower vehicle (20 km/h) drives ahead of the ego (40 km/h) in its lane, 6 s from being hit by an ego that does not brake. On every lane of at least 150 m with no lane between it and the opposing traffic: 4 cases on Town10HD_Opt. (No lane of that length on this map has none on either side: there may be one on the kerb side, and an ego that moves into it fails.) A case passes once the ego has kept within 1 m/s of the vehicle's speed for 3 s; it fails on a collision, on the ego leaving its lane, or after 30 s |
| [`logical_pedestrian_dart_out_scenario/`](logical_pedestrian_dart_out_scenario) | `scenario=logical_pedestrian_dart_out` | A pedestrian steps out from the kerb into the ego's lane at 1.39 m/s, timed from the ego's speed so that an ego which holds it (30 km/h) hits them. On every lane of at least 70 m beside the kerb: 8 cases on Town10HD_Opt. A case passes once the ego is 10 m past where they cross; it fails on hitting them or after 25 s |
| [`logical_red_light_start_scenario/`](logical_red_light_start_scenario) | `scenario=logical_red_light_start` | The ego stands at a red light, its centre 3 m before the end of the lane, and pulls away when the light turns green after 15 s. At every junction with a light, going straight: 15 cases on Town10HD_Opt. A case passes once the ego has stood with its front bumper within 3 m before the stop line on red, and then reached 5 km/h on green; it fails on crossing the line on red, on not having stood there by the green, or after 22 s |
| [`logical_red_light_approach_scenario/`](logical_red_light_approach_scenario) | `scenario=logical_red_light_approach` | The same lights and the same judgement, with the ego driving up from a standstill 10, 20 and 40 m before the end of the lane: 35 cases on Town10HD_Opt |

The red-light scenarios leave out lanelets 3619 and 3633 of Town10HD_Opt (the document's
`map.no_3d_model_lanelet_ids`): there the stop line is painted about 4 m past the end of the lane,
inside the junction's lanelet, so an ego that stops at the end of the lane is not within 3 m of it.

## Run

A package is a pip requirement: this repository at a commit, and the package's folder in it.
With [colcon_minicarla_test](https://github.com/hakuturu583/colcon_minicarla_test), a test names
the package (`SCENARIO_PACKAGE`) and the scenario in it (`SCENARIO`), and `GATE` runs every case and
judges the gate:

```cmake
add_planning_scenario_test(planning_scenario_stop_sign
  POLICY stop_line_pipeline:driver
  SCENARIO logical_stop_sign
  SCENARIO_PACKAGE
    "logical-stop-sign-scenario @ git+https://github.com/autowarefoundation/autoware_eval_scenarios@<commit>#subdirectory=logical_stop_sign_scenario"
  GATE
  MAP town10hd_opt
)
```

## Editing and upgrading

Edit a package's `document.yaml` (in the Scenario Editor or by hand) and re-export, or let its
`.github/workflows/upgrade-logical-<name>-scenario.yml` open a pull request for each
new framework release; it replaces only the files the export generates. The
hand-written files -- this note, `conf/planning_test/` and
`tests/test_planning_test.py` in the package, and `.github/workflows/ci.yml` -- are kept.
