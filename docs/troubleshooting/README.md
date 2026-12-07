# Troubleshooting

## UI does not show the current device state

Reload the page.

## Services do not build or start

1. Open the Tilt dashboard (http://localhost:10360/) and check each service. A green container can still have errors in
   its logs.
2. Follow the logs of the failing service: `task logs SERVICE=<name>` from the station folder, or
   `docker logs <container>`.
3. Open a shell in the container: `task exec SERVICE=<name>`.

## Device not detected

- Serial devices: compare `ls /dev/serial/by-id/` with the `com_port` in the station config.
- Cameras: check `lsusb -t`. Cameras must enumerate as USB 3; reseat the cable until they do.
- ZED camera: requires the NVIDIA container runtime. Without it the service is skipped.

## Configuration errors

- URLs shared between services must match: [Cross-service URLs](../configuration/README.md#cross-service-urls).
- Every ROS 2 service needs `network_mode: host` and `stop_signal: SIGINT` in `docker-compose.yml`.

Service-specific issues are covered in each service's README under `services/`.
