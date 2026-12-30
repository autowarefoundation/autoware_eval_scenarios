# autoware_eval_scenarios

Scenarios that evaluate Autoware's driving in CARLA, run by
[autoware_carla_scenario](https://github.com/autowarefoundation/autoware_carla_scenario).
Each folder below is a scenario package of its own, with its own lockfile, tests
and README.

## Scenarios

Open a scenario in the [Scenario Editor](https://autowarefoundation.github.io/autoware_carla_scenario/editor/), in the browser:

| Scenario | Id | Scenario Editor |
| --- | --- | --- |
| [Cut-in from the left, on any road that has room for one](left_cut_in_scenario/) | `left_cut_in` | [Open in the editor](https://autowarefoundation.github.io/autoware_carla_scenario/editor/?package=https://github.com/autowarefoundation/autoware_eval_scenarios/tree/HEAD/left_cut_in_scenario) |
| [Slower vehicle ahead, on any road with no lane to pass in](lead_vehicle_scenario/) | `lead_vehicle` | [Open in the editor](https://autowarefoundation.github.io/autoware_carla_scenario/editor/?package=https://github.com/autowarefoundation/autoware_eval_scenarios/tree/HEAD/lead_vehicle_scenario) |
| [Pedestrian stepping out from the kerb, on any road beside one](pedestrian_step_out_scenario/) | `pedestrian_step_out` | [Open in the editor](https://autowarefoundation.github.io/autoware_carla_scenario/editor/?package=https://github.com/autowarefoundation/autoware_eval_scenarios/tree/HEAD/pedestrian_step_out_scenario) |
| [Driving up to a red light, at any junction that has one](red_light_approach_scenario/) | `red_light_approach` | [Open in the editor](https://autowarefoundation.github.io/autoware_carla_scenario/editor/?package=https://github.com/autowarefoundation/autoware_eval_scenarios/tree/HEAD/red_light_approach_scenario) |
| [Waiting at a red light, at any junction that has one](red_light_start_scenario/) | `red_light_start` | [Open in the editor](https://autowarefoundation.github.io/autoware_carla_scenario/editor/?package=https://github.com/autowarefoundation/autoware_eval_scenarios/tree/HEAD/red_light_start_scenario) |
| [Stop sign, on any road that has one](stop_sign_scenario/) | `stop_sign` | [Open in the editor](https://autowarefoundation.github.io/autoware_carla_scenario/editor/?package=https://github.com/autowarefoundation/autoware_eval_scenarios/tree/HEAD/stop_sign_scenario) |

## Run one

From the scenario's folder, for example:

```bash
cd stop_sign_scenario
uv sync --locked
uv run scenario --multirun 'scenario=stop_sig[n]' map=stop_sign_map
```

That runs every case; the scenario's name is written as a pattern because only a
pattern makes a batch. The folder's README has its commands. To run the scenarios from Autoware's
planner packages, see [AUTOWARE_TESTING.md](AUTOWARE_TESTING.md).
