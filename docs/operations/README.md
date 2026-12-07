# Operations

## Station Commands

Run from a station folder, e.g. `deployments/fr3_duo_example`.

### Development (Tilt, live reload)

| Command                 | Effect                                            |
| ----------------------- | ------------------------------------------------- |
| `task start`            | Start all services; builds images on first run    |
| `task stop`             | Stop all services                                 |
| `task restart`          | Stop, then start                                  |
| `task build`            | Rebuild all images, e.g. after dependency changes |
| `NO_CACHE=1 task build` | Rebuild without the layer cache                   |

### Production (Docker Compose)

| Command             | Effect                                       |
| ------------------- | -------------------------------------------- |
| `task build-prod`   | Build production images                      |
| `task start-prod`   | Start the stack; run `task build-prod` first |
| `task stop-prod`    | Stop the stack                               |
| `task restart-prod` | Stop, then start                             |

### Inspection

| Command                    | Effect                              |
| -------------------------- | ----------------------------------- |
| `task logs`                | Follow logs of all services         |
| `task logs SERVICE=<name>` | Follow logs of one compose service  |
| `task exec SERVICE=<name>` | Open a shell in a running container |

The ZED camera is built and started only when the NVIDIA container runtime is available.

## Single-Service Commands

Run from the repository root. `SERVICE` is the folder name under `services/<group>/`.

```bash
task list-services
task build   SERVICE=franka-robot
task start   SERVICE=franka-robot
task stop    SERVICE=franka-robot
task restart SERVICE=franka-robot
task logs    SERVICE=franka-robot
task exec    SERVICE=franka-robot
```

Set `BUILD_TARGET=prod` to build the production image of a single service.

## Data

Episodes and datasets are written to `data/` in the repository, or to `DATA_ROOT` if set in the station's `.env`.

| Path                       | Contents                                              |
| -------------------------- | ----------------------------------------------------- |
| `data/raw_episodes/`       | Episodes as recorded                                  |
| `data/processed_episodes/` | Episodes converted to MCAP                            |
| `data/datasets/`           | Exported datasets ([Datasets](../datasets/README.md)) |
