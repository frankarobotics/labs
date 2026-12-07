# Datasets

Processed episodes are exported to LeRobot v3.0 datasets by the dataset-builder service. Run the commands from the
repository root. All CLI flags and the policy contract are described in the
[dataset-builder README](../../services/pipeline/dataset-builder/README.md).

```bash
task dataset-builder-create DATASET_NAME=my-dataset
```

The dataset is written to `data/datasets/lerobot/<DATASET_NAME>`.

## Variables

| Variable           | Effect                                                                   |
| ------------------ | ------------------------------------------------------------------------ |
| `FROM`, `TO`       | Date range, inclusive, `YYYY-MM-DD`                                      |
| `TASK_DESC`        | Task description, case-insensitive substring                             |
| `EPISODE_ID`       | Include only this episode UUID                                           |
| `EXCLUDE_ID`       | Exclude this episode UUID                                                |
| `LIMIT`            | Maximum number of episodes                                               |
| `INCLUDE_FAILED`   | `1` to include episodes saved as failed                                  |
| `DRY_RUN`          | `1` to list matched episodes without converting                          |
| `INPUT_MCAP`       | Convert one MCAP file instead of discovering episodes                    |
| `EPISODES_DIR`     | Episode root, default `/workspace/data/processed_episodes`               |
| `DEPLOYMENT_DIR`   | Station folder, default `/workspace/deployments/fr3_duo_example`         |
| `CLI_ARGS`         | Extra flags, e.g. `CLI_ARGS="--fps 30 --output /workspace/data/out"`     |
| `DATA_ROOT`        | Host folder mounted at `/workspace/data`, default `./data`               |
| `DEPLOYMENTS_ROOT` | Host folder mounted at `/workspace/deployments`, default `./deployments` |

Paths passed to the container start with `/workspace`. Defaults can be stored in a `.env` at the repository root; see
[`.env.example`](../../.env.example).

```bash
task dataset-builder-create DATASET_NAME=may FROM=2026-05-01 TO=2026-05-31
task dataset-builder-create DATASET_NAME=pick TASK_DESC="Pick red box" INCLUDE_FAILED=1
task dataset-builder-create DATASET_NAME=preview DRY_RUN=1
```

## Shell Access

```bash
task dataset-builder-run                      # interactive shell
task dataset-builder-run CMD='uv run pytest'  # test suite
```
