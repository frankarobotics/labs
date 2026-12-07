# LABS

**L**earning & **A**cquisition of **B**ehaviors **S**uite

> **Prototype:** this stack is under active development and subject to breaking changes.

LABS is a containerized robotics data platform. It teleoperates robots, records episodes from actuators, sensors and
input devices over ROS 2, stores them as MCAP and exports them as LeRobot v3.0 datasets for model training.

![Data Collection UI](docs/assets/data-collection-ui-preview.gif)

## Quick Start

```bash
./scripts/bootstrap.sh && bash
task install:dependencies
task submodules-update

cd deployments/fr3_duo_example
task start
```

Before the first start, configure the station for your hardware: [Getting Started](docs/getting-started/README.md).

## Documentation

| Topic                                             | Contents                                                   |
| ------------------------------------------------- | ---------------------------------------------------------- |
| [Getting Started](docs/getting-started/README.md) | Requirements, installation, first run                      |
| [Configuration](docs/configuration/README.md)     | Station configs, recorded topics, tasks, optional services |
| [Recording Episodes](docs/recording/README.md)    | Recording workflow in the UI                               |
| [Operations](docs/operations/README.md)           | Starting, stopping, logs, production mode                  |
| [Datasets](docs/datasets/README.md)               | Exporting episodes to LeRobot datasets                     |
| [Development](docs/development/README.md)         | Live reload, debugging, formatting and linting             |
| [Troubleshooting](docs/troubleshooting/README.md) | Common problems                                            |
| [Architecture](docs/architecture/README.md)       | Services, repository layout, diagrams                      |

Each service under `services/` has its own README with service-specific details.

## Supported Hardware

| Role      | Hardware                                  |
| --------- | ----------------------------------------- |
| Actuators | Franka FR3 (Duo), Robotiq 2F-85 gripper   |
| Input     | Franka GELLO                              |
| Sensors   | Intel RealSense D400/D500, Stereolabs ZED |

Other hardware can be added as a new service; see [CONTRIBUTING.md](CONTRIBUTING.md).

## Known Limitations

- No episode playback or management in the data collection UI.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Release notes are in [CHANGELOG.md](CHANGELOG.md).
