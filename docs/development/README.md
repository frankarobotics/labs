# Development

## Live Reload

`task start` in a station folder runs the stack under Tilt. Source changes are synced into the running containers:

| Service type                                                               | On change                          |
| -------------------------------------------------------------------------- | ---------------------------------- |
| Python services                                                            | `src/` synced, container restarted |
| data-collection-ui                                                         | `app/` synced, Vite hot reload     |
| C++ ROS 2 services (franka-robot, controller-coordinator, robotiq-gripper) | Full image rebuild                 |

Changes to dependencies or Dockerfiles need `task build`.

## Debugging

Start a process under debugpy inside the container:

```bash
uv run python -m debugpy --listen 0.0.0.0:5678 --wait-for-client -m src.<module>.main
```

Attach from VS Code with _Run and Debug_ > _Python: Remote Attach_ on `localhost:5678`.

## Code Quality

Run from the repository root.

| Command                 | Effect                               |
| ----------------------- | ------------------------------------ |
| `task format`           | Format Python, JSON, Markdown, shell |
| `task format-check`     | Check formatting only                |
| `task lint`             | Fix lint issues                      |
| `task lint-check`       | Check linting only                   |
| `task links-check`      | Check relative links in Markdown     |
| `task pre-commit-check` | Run all checks                       |

## CI

`.github/workflows/ci.yml` runs on pull requests and pushes to `main`:

| Job                 | Check                                        |
| ------------------- | -------------------------------------------- |
| Format, lint, links | `task pre-commit-check`                      |
| Secret scan         | gitleaks over the pushed or proposed commits |
| DCO sign-off        | `scripts/check-dco.sh`, pull requests only   |

## Task Layout

`Taskfile.yml` at the root only includes the files in `taskfiles/`:

| File                       | Tasks                                         |
| -------------------------- | --------------------------------------------- |
| `taskfiles/services.yml`   | Single-service build, start, stop, logs, exec |
| `taskfiles/dataset.yml`    | Dataset export                                |
| `taskfiles/quality.yml`    | Formatting and linting                        |
| `taskfiles/submodules.yml` | Third-party submodules                        |
| `taskfiles/install.yml`    | Tool installation, namespaced as `install:`   |

Each station has its own `Taskfile.yml` for running the full stack.

## Adding a Service

See [CONTRIBUTING.md](../../CONTRIBUTING.md#adding-a-new-service).
