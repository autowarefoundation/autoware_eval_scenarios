# autoware_eval_scenarios

Scenarios that evaluate Autoware's driving in CARLA, run by
[autoware_carla_scenario](https://github.com/autowarefoundation/autoware_carla_scenario).
Each folder below is a scenario package of its own, with its own lockfile, tests
and README.

## Scenarios

Open a scenario in the [Scenario Editor](https://autowarefoundation.github.io/autoware_carla_scenario/editor/), in the browser:

| Scenario | Id | Scenario Editor |
| --- | --- | --- |
| [Stop sign](stop_sign_scenario/) | `stop_sign` | [Open in the editor](https://autowarefoundation.github.io/autoware_carla_scenario/editor/?package=https://github.com/autowarefoundation/autoware_eval_scenarios/tree/HEAD/stop_sign_scenario) |
| [Cut-in from the left, on any road that has room for one](logical_cut_in_scenario/) | `logical_cut_in` | [Open in the editor](https://autowarefoundation.github.io/autoware_carla_scenario/editor/?package=https://github.com/autowarefoundation/autoware_eval_scenarios/tree/HEAD/logical_cut_in_scenario) |
| [Slower vehicle ahead, on any road with no lane to pass in](logical_lead_vehicle_scenario/) | `logical_lead_vehicle` | [Open in the editor](https://autowarefoundation.github.io/autoware_carla_scenario/editor/?package=https://github.com/autowarefoundation/autoware_eval_scenarios/tree/HEAD/logical_lead_vehicle_scenario) |
| [Pedestrian stepping out from the kerb, on any road beside one](logical_pedestrian_dart_out_scenario/) | `logical_pedestrian_dart_out` | [Open in the editor](https://autowarefoundation.github.io/autoware_carla_scenario/editor/?package=https://github.com/autowarefoundation/autoware_eval_scenarios/tree/HEAD/logical_pedestrian_dart_out_scenario) |
| [Driving up to a red light, at any junction that has one](logical_red_light_approach_scenario/) | `logical_red_light_approach` | [Open in the editor](https://autowarefoundation.github.io/autoware_carla_scenario/editor/?package=https://github.com/autowarefoundation/autoware_eval_scenarios/tree/HEAD/logical_red_light_approach_scenario) |
| [Waiting at a red light, at any junction that has one](logical_red_light_start_scenario/) | `logical_red_light_start` | [Open in the editor](https://autowarefoundation.github.io/autoware_carla_scenario/editor/?package=https://github.com/autowarefoundation/autoware_eval_scenarios/tree/HEAD/logical_red_light_start_scenario) |
| [Stop sign, on any road that has one](logical_stop_sign_scenario/) | `logical_stop_sign` | [Open in the editor](https://autowarefoundation.github.io/autoware_carla_scenario/editor/?package=https://github.com/autowarefoundation/autoware_eval_scenarios/tree/HEAD/logical_stop_sign_scenario) |

## Run one

From the scenario's folder, for example:

```bash
cd stop_sign_scenario
uv sync --locked
uv run scenario scenario=stop_sign map=stop_sign_map
```

The folder's README has its commands. To run the scenarios from Autoware's
planner packages, see [AUTOWARE_TESTING.md](AUTOWARE_TESTING.md).
