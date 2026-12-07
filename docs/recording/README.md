# Recording Episodes

The data collection UI (http://localhost:4000/) records episodes while you teleoperate the robots, and lists recorded
episodes for review.

## Workflow

1. **Check devices.** All device indicators in the UI must be green.
2. **Select a task.** Click _Change task_ and pick one of the tasks defined in `config_tasks.yml`
   ([Task Configuration](../configuration/README.md#tasks)).
3. **Start teleoperation.** Press _Start teleoperation_.
4. **Synchronize.** Put the input devices in a suitable start pose and press _Reset robot position_. The robots move to
   the pose of the input devices. Hold the input devices still until the robots arrive; from then on the robots mirror
   them.
5. **Record.** Start and stop recordings as needed. After each stop, choose _discard_, _save as failed_ or _save as
   successful_.
6. **Stop teleoperation.** Press _Stop teleoperation_ before leaving the input devices.
7. **Review.** Recorded episodes appear in the _Episodes_ tab and under `data/` in the repository. By default both raw
   and processed episodes are kept ([Data Processor storage](../configuration/README.md#data-processor-storage)).
8. **Shut down.** Run `task stop` before powering off the PC or devices.

The three main buttons at the bottom of the UI are also bound to the keys `a`, `b` and `c`, so a foot pedal that emits
those keys can drive them hands-free.

## Robot Errors

Franka errors are normally recovered automatically. If not, or if a robot is in an unsuitable pose:

1. Switch to _Programming mode_ in Desk (`https://<robot-ip>/desk`) and move the robot to a suitable pose.
2. Switch back to _Execution mode_.
3. Restart the `franka-robot` service in Tilt if needed and continue.

## State Machines

- [Workflow state machine](../architecture/workflow-state-machine.svg)
- [Recording state machine](../architecture/recording-state-machine.svg)
