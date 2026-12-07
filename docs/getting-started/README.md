# Getting Started

## Requirements

### Hardware

| Component | Requirement                                                                                        |
| --------- | -------------------------------------------------------------------------------------------------- |
| CPU       | 8+ physical cores, amd64/x86_64 (required for FCI communication with Franka robots)                |
| RAM       | 8 GB minimum, 16 GB recommended                                                                    |
| Network   | Wired Ethernet to each Franka controller, each arm on a reachable static IP; internet for building |
| USB       | Enough USB 3.0 ports for GELLO, Robotiq serial adapters and cameras                                |
| GPU       | NVIDIA GPU with CUDA, only for the ZED camera                                                      |
| Storage   | 70 GB free, plus space for recorded episodes                                                       |

### Software

- Docker Engine and Docker Compose
- NVIDIA driver and NVIDIA container runtime, only for GPU services such as the ZED camera; see the
  [ZED Camera README](../../services/sensors/zed-camera/README.md)
- ROS 2 Jazzy on the host, only to run nodes outside the containers

## Installation

If VS Code is installed as a Snap, run these steps in a native terminal rather than the VS Code terminal.

```bash
./scripts/bootstrap.sh && bash   # installs go-task
task install:dependencies        # installs uv, ruff, shfmt, tilt, jq, yq
task submodules-update           # fetches third-party driver sources
```

The project uses two tools:

- [Task](https://taskfile.dev/) runs all build and run commands. `task -l` lists them.
- [Tilt](https://tilt.dev/) builds the containers and reloads them on code changes. Its dashboard runs at
  http://localhost:10360/.

## Configure the Station

Every physical setup is a folder under `deployments/`. The reference station is `deployments/fr3_duo_example`, built for
the Franka Vision & Manipulation Kit (dual FR3 arms, two Robotiq grippers, two GELLOs, one ZED and two RealSense D405
cameras).

With that kit, only the device identifiers need to change:

| File                          | Field           | Value                                                   |
| ----------------------------- | --------------- | ------------------------------------------------------- |
| `config_franka_robot.yml`     | `robot_ip`      | Static IP of each arm                                   |
| `config_robotiq_gripper.yml`  | `com_port`      | FTDI USB-TO-RS-485 adapter from `ls /dev/serial/by-id/` |
| `config_gello.yml`            | `com_port`      | OpenRB-150 device from `ls /dev/serial/by-id/`          |
| `config_realsense_camera.yml` | `serial_number` | 12-digit number on the camera label                     |

Plug in one device at a time to tell left and right devices of the same type apart. Device details are in the
[Robotiq](../../services/actuators/robotiq-gripper/README.md#configuration),
[GELLO](../../services/input/franka-gello/README.md#configuration) and
[RealSense](../../services/sensors/realsense-camera/README.md#configuration) READMEs.

For a different hardware setup, create a new station: [Configuration](../configuration/README.md#creating-a-station).

## Prepare the Hardware

- Franka robots powered on, brakes unlocked, FCI enabled.
- All other devices powered and connected. Cameras must enumerate as USB 3; check with `lsusb -t` and reseat the cable
  if a camera shows up as USB 2.

## First Run

```bash
cd deployments/fr3_duo_example
task start
```

The first start builds all images, which takes a while.

| Dashboard          | URL                        |
| ------------------ | -------------------------- |
| Tilt               | http://localhost:10360/    |
| Data collection UI | http://localhost:4000/     |
| API (Swagger)      | http://localhost:3001/docs |

The stack is healthy when every device in the UI shows a green indicator and the camera streams are visible. A green
container in Tilt does not guarantee a healthy service; see [Troubleshooting](../troubleshooting/README.md) if anything
is missing.

Next: [Recording Episodes](../recording/README.md).
