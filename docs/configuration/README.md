# Configuration

Each folder under `deployments/` is one station: a hardware layout with its device mappings and settings. Stations run
the same services with different configuration, so no service code changes between stations.

## Station Files

### Pipeline

| File                         | Contents                                                                                                                       |
| ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| `config_station.yml`         | Station ID, teleoperation mapping, every recorded ROS 2 topic                                                                  |
| `config_tasks.yml`           | Tasks available for recording ([Tasks](#tasks))                                                                                |
| `config_data_collection.yml` | [data-collection](../../services/pipeline/data-collection/README.md) settings and data-recorder connection                     |
| `config_data_recorder.yml`   | [data-recorder](../../services/pipeline/data-recorder/README.md) settings                                                      |
| `config_data_processor.yml`  | [data-processor](../../services/pipeline/data-processor/README.md) settings and data-collection connection                     |
| `config_contract_gr00t.yml`  | Policy contract used for dataset export ([dataset-builder](../../services/pipeline/dataset-builder/README.md#policy-contract)) |

### Hardware

| File                                | Contents                                                                                                                           |
| ----------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| `config_franka_robot.yml`           | Franka FR3 IPs and ROS namespaces                                                                                                  |
| `config_controller_coordinator.yml` | [Controller lifecycle](../../services/actuators/controller-coordinator/src/controller_coordinator/README.md) for the Franka robots |
| `config_robotiq_gripper.yml`        | [Robotiq gripper](../../services/actuators/robotiq-gripper/README.md) serial ports                                                 |
| `config_gello.yml`                  | [GELLO](../../services/input/franka-gello/README.md) serial ports                                                                  |
| `config_realsense_camera.yml`       | [RealSense](../../services/sensors/realsense-camera/README.md) serial numbers and namespaces                                       |
| `config_zed_camera.yml`             | [ZED](../../services/sensors/zed-camera/README.md) serial number and resolution                                                    |

### Orchestration

| File                        | Contents                                                                            |
| --------------------------- | ----------------------------------------------------------------------------------- |
| `.env.example`              | Copy to `.env` to set `DATA_ROOT` or select [optional services](#optional-services) |
| `docker-compose.yml`        | Services and volume mounts                                                          |
| `docker-compose.<name>.yml` | [Optional service](#optional-services) override                                     |
| `Tiltfile`                  | Development builds and live reload                                                  |
| `Taskfile.yml`              | Station commands ([Operations](../operations/README.md))                            |
| `cyclonedds.xml`            | CycloneDDS settings for ROS 2                                                       |

## Services

| Compose service          | Required when                             |
| ------------------------ | ----------------------------------------- |
| `data-collection`        | Always                                    |
| `data-collection-ui`     | Always                                    |
| `data-recorder`          | Always                                    |
| `data-processor`         | Always                                    |
| `franka-robot`           | Franka FR3 arms are used                  |
| `controller-coordinator` | Franka FR3 arms are used                  |
| `robotiq-gripper`        | Robotiq grippers are used                 |
| `franka-gello`           | GELLO is the teleoperation device         |
| `realsense-camera-wrist` | RealSense cameras are used                |
| `zed-camera-head`        | A ZED camera is used; needs an NVIDIA GPU |

## Station Config

### Topic names

Topics under `embodiment.teleop_robots` are relative to the robot's `namespace`:

```yaml
- id: left_arm
  config:
    namespace: left
    leader_topic: leader/gello/joint_states # /left/leader/gello/joint_states
    follower_topic: gello/joint_states # /left/gello/joint_states
```

Topics starting with `/` are absolute. Topics under `observer_devices` and `other_topics` are always absolute.

### Recorded topics

`config_station.yml` is the only source of what the data-recorder records:

| Section            | Recorded                                                  |
| ------------------ | --------------------------------------------------------- |
| `teleop_robots`    | `follower_topic` only; leader topics are inputs           |
| `observer_devices` | Every configured camera stream and `ROBOT_OBSERVER` topic |
| `other_topics`     | Every listed topic                                        |

Cameras declare their calibration stream under `info`:

```yaml
- id: wrist_left
  type: REALSENSE_CAMERA
  config:
    rgb:
      topic: /wrist_camera_left/camera/color/image_raw
    info:
      topic: /wrist_camera_left/camera/color/camera_info
```

`embodiment.other_topics` holds topics that belong to no device and have no dataset role: `ROS_INFRA` for the ROS graph
topics every station publishes, `USER_TOPICS` for anything else:

```yaml
other_topics:
  - id: ros_infra
    type: ROS_INFRA
    config:
      topics: [/parameter_events, /rosout, /tf, /tf_static]

  - id: force_torque
    type: USER_TOPICS
    config:
      topics: [/left/ft_sensor/wrench]
```

## Tasks

`config_tasks.yml` lists the tasks operators can select in the UI. Episodes reference tasks by `id`.

| Field                   | Required | Contents                                             |
| ----------------------- | -------- | ---------------------------------------------------- |
| `id`                    | yes      | UUID, e.g. from `uuidgen`                            |
| `name`                  | yes      | Name shown in the UI                                 |
| `description`           | no       | Task description                                     |
| `version`               | no       | Revision of the task                                 |
| `language_instructions` | no       | Step-by-step instructions for language model context |
| `metadata`              | no       | Key-value pairs for filtering or categorization      |

Tasks are loaded when data-collection starts. Restart it after editing the file.

## Cross-Service URLs

These URLs appear in more than one file and must match:

| Service                     | Files                                                                                                 |
| --------------------------- | ----------------------------------------------------------------------------------------------------- |
| data-collection (port 3001) | `config_data_collection.yml` `data_collection.url`, `config_data_processor.yml` `data_collection.url` |
| data-recorder (port 3002)   | `config_data_recorder.yml` `url`, `config_data_collection.yml` `data_recorder.url`                    |

## Data Processor Storage

`delete_raw_episode` in `config_data_processor.yml` controls whether raw episodes are deleted after processing. The
default `false` keeps them so they can be converted again later, at the cost of disk space.

## Optional Services

Optional services are compose overrides named `docker-compose.<name>.yml` and are off by default. A station enables them
with `COMPOSE_FILE` in its `.env`, which Tilt, the prod tasks and plain `docker compose` all read:

```bash
COMPOSE_FILE=docker-compose.yml:docker-compose.nomadic.yml
```

To switch one on or off:

- **Development:** `task stop`, edit `.env`, `task start`.
- **Production:** build the image once from the repository root with `task build SERVICE=<service> BUILD_TARGET=prod`
  (`task build-prod` builds only the base services), edit `.env`, then `task start-prod`.

Do not export `COMPOSE_FILE` in the shell; it overrides `.env`. An override may add services and add new environment
keys to base services, but must not replace an existing key or volume, so file order never matters.

All services use host networking. Pick ports from these ranges:

| Ports     | Use                       |
| --------- | ------------------------- |
| 3001-3049 | Always-on internal API    |
| 3050-3099 | Optional internal service |
| 4000+     | User-facing               |

| Override                     | Service                                                                                  | Port |
| ---------------------------- | ---------------------------------------------------------------------------------------- | ---- |
| `docker-compose.nomadic.yml` | [nomadic-episode-annotator](../../services/pipeline/nomadic-episode-annotator/README.md) | 3050 |

## Creating a Station

1. Copy the reference station:

   ```bash
   cp -r deployments/fr3_duo_example deployments/my_station
   ```

2. In `config_station.yml`, set a unique `metadata.station_id` and describe your robots under `embodiment.teleop_robots`
   and your cameras and sensors under `embodiment.observer_devices`.
3. In `config_data_recorder.yml`, adjust the service URL and output path.
4. Update the hardware configs (serial ports, device IDs, namespaces, calibration offsets) and delete those for devices
   you do not have.
5. In `docker-compose.yml`, remove services for missing devices ([Services](#services)) and update volume mounts for
   renamed config files. Every ROS 2 service needs `network_mode: host` for DDS discovery and `stop_signal: SIGINT` for
   a clean `ros2 launch` shutdown.
6. If you removed services, remove them from `SERVICES` in the station `Taskfile.yml` and from the `Tiltfile`.
7. Start the station: [Getting Started](../getting-started/README.md#first-run).
