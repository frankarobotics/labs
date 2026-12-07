# Architecture

LABS runs as containerized services grouped by role. The data collection UI drives the data-collection service, which
starts and stops recording of the ROS 2 topics published by actuators, input devices and sensors. Recorded episodes are
processed to MCAP and can be exported as LeRobot v3.0 datasets.

![Architecture](labs-architecture.svg)

## Data Flow

1. Configure the station ([Configuration](../configuration/README.md)).
2. Record episodes through the UI ([Recording Episodes](../recording/README.md)).
3. data-processor converts each saved episode to MCAP.
4. dataset-builder exports episodes to a dataset ([Datasets](../datasets/README.md)).

State machines of the data-collection service:

- [Workflow](workflow-state-machine.svg)
- [Recording](recording-state-machine.svg)

## Services

| Group     | Service                                                                                                        | Role                                     |
| --------- | -------------------------------------------------------------------------------------------------------------- | ---------------------------------------- |
| pipeline  | [data-collection](../../services/pipeline/data-collection/README.md)                                           | FastAPI orchestrator and state machines  |
| pipeline  | [data-collection-ui](../../services/pipeline/data-collection-ui/README.md)                                     | Web UI                                   |
| pipeline  | [data-recorder](../../services/pipeline/data-recorder/README.md)                                               | Records ROS 2 topics                     |
| pipeline  | [data-processor](../../services/pipeline/data-processor/README.md)                                             | Converts episodes to MCAP, encodes video |
| pipeline  | [dataset-builder](../../services/pipeline/dataset-builder/README.md)                                           | Exports LeRobot datasets                 |
| pipeline  | [nomadic-episode-annotator](../../services/pipeline/nomadic-episode-annotator/README.md)                       | Optional automatic episode annotation    |
| actuators | franka-robot                                                                                                   | Franka FR3 driver                        |
| actuators | [controller-coordinator](../../services/actuators/controller-coordinator/src/controller_coordinator/README.md) | ros2_control lifecycle for Franka        |
| actuators | [robotiq-gripper](../../services/actuators/robotiq-gripper/README.md)                                          | Robotiq 2F-85 driver                     |
| input     | [franka-gello](../../services/input/franka-gello/README.md)                                                    | GELLO teleoperation                      |
| sensors   | [realsense-camera](../../services/sensors/realsense-camera/README.md)                                          | Intel RealSense driver                   |
| sensors   | [zed-camera](../../services/sensors/zed-camera/README.md)                                                      | Stereolabs ZED driver                    |

Shared Python code for the pipeline services lives in `services/pipeline/packages/`.

## Technology

| Area           | Stack                             |
| -------------- | --------------------------------- |
| Orchestration  | Docker Compose, Tilt, Task        |
| Robotics       | ROS 2 Jazzy, CycloneDDS           |
| Services       | Python 3.12, FastAPI, uv          |
| UI             | React, TypeScript                 |
| Recording      | `ros2 bag`, MCAP                  |
| Media          | FFmpeg, Foxglove-compatible video |
| Dataset format | LeRobot v3.0                      |

## Repository Layout

| Path           | Contents                                                           |
| -------------- | ------------------------------------------------------------------ |
| `deployments/` | One folder per station                                             |
| `services/`    | Services, grouped into `actuators`, `input`, `pipeline`, `sensors` |
| `docs/`        | Documentation                                                      |
| `taskfiles/`   | Task definitions included by the root `Taskfile.yml`               |
| `scripts/`     | Bootstrap and helper scripts                                       |
| `data/`        | Episodes and datasets, created at runtime                          |

## Editing the Diagrams

The architecture diagram is defined in [`workspace.dsl`](workspace.dsl) with the
[Structurizr DSL](https://docs.structurizr.com/dsl). [`workspace.json`](workspace.json) stores the diagram layout.

Start Structurizr and open http://localhost:8080:

```bash
docker run -it --rm \
  -p 8080:8080 \
  --user $(id -u):$(id -g) \
  -v $(git rev-parse --show-toplevel)/docs/architecture:/usr/local/structurizr \
  structurizr/structurizr local
```

To export, open the diagram, choose _Export diagram and key/legend to PNG/SVG_ in the toolbar and save the SVG to
`docs/architecture/`.
