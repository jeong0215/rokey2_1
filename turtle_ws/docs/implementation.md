# Implementation: turtle_coverage (ROS 2 / Python)

## Summary
Implemented the `turtle_coverage` ament_python package based on `docs/design.md` and `docs/requirements.md`.

The implementation provides:
- **FR-01**: Startup sequence in `coverage_controller` waits for `/spawn`, calls `/reset` for a deterministic start, then spawns `turtle2` at `(5.5, 5.5, 0.0)`. It waits for both `/turtle1/pose` and `/turtle2/pose` before moving.
- **FR-02**: A 0.5-step grid is generated over the usable area `0.5..10.5` on both axes (21x21 = 441 targets). A target is marked visited only when Turtle 1's actual pose comes within `visit_radius` (default `0.20`) during motion. No teleport services are used during exploration.
- **FR-03**: Primary coverage uses a boustrophedon (lawnmower) route. Already-visited targets are skipped (including opportunistic visits during detours). Control slows near goals/obstacles to reduce overshoot.
- **FR-04**: `obstacle_controller` drives `turtle2` as a dynamic obstacle with a configurable patrol pattern (default `line`, bounded horizontal patrol with 180-degree turns near bounds). It also supports `circle` and `figure8` patterns.
- **FR-05**: `coverage_controller` monitors Turtle 2 distance and uses a reactive safety state machine (`EXPLORING/REVISITING -> AVOIDING -> WAITING -> resume`). It stops, turns away, performs a short sidestep, waits when blocked, and applies wall-safety clamping. Unsafe blocked goals are recorded and deferred.
- **FR-06**: Missed/unvisited targets are detected from the visited map. After the primary pass, nearest-unvisited revisit passes run (default up to 3). Unresolved targets are recorded as `UNREACHABLE_OR_UNSAFE`.
- **FR-07**: Tracks coverage %, cumulative distances for Turtle 1 and Turtle 2, and collision events (hysteresis-based event count). Logs periodic `[METRICS]` lines and prints a final `=== COVERAGE SUMMARY ===` with `PASS/FAIL`.

## Files Created
- `src/turtle_coverage/package.xml` - ROS 2 package manifest (ament_python, deps: rclpy, geometry_msgs, std_msgs, std_srvs, turtlesim, launch, launch_ros)
- `src/turtle_coverage/setup.py` - Python package setup and console entry points
- `src/turtle_coverage/setup.cfg` - install script dirs
- `src/turtle_coverage/resource/turtle_coverage` - ament resource marker
- `src/turtle_coverage/launch/coverage.launch.py` - launches turtlesim + obstacle_controller + coverage_controller
- `src/turtle_coverage/turtle_coverage/__init__.py`
- `src/turtle_coverage/turtle_coverage/params.py` - default parameters/constants
- `src/turtle_coverage/turtle_coverage/grid.py` - grid generation, actual-path visited marking, coverage stats
- `src/turtle_coverage/turtle_coverage/planner.py` - boustrophedon planner + nearest-unvisited revisit ordering
- `src/turtle_coverage/turtle_coverage/safety.py` - angle/distance helpers, escape heading, collision event tracker
- `src/turtle_coverage/turtle_coverage/obstacle_controller.py` - Turtle 2 dynamic obstacle node
- `src/turtle_coverage/turtle_coverage/coverage_controller.py` - Turtle 1 exploration/avoidance/metrics node
- `docs/implementation.md` - this file

## How to Build (NOT RUN)
From workspace root (`/home/rokey/turtle_ws`):

```bash
# source ROS 2 environment first (example)
# source /opt/ros/<distro>/setup.bash
colcon build --packages-select turtle_coverage
source install/setup.bash
```

## How to Run (NOT RUN)
Launch everything (turtlesim + both controllers):

```bash
ros2 launch turtle_coverage coverage.launch.py
```

Run nodes manually (if turtlesim is already running):

```bash
ros2 run turtlesim turtlesim_node
ros2 run turtle_coverage obstacle_controller
ros2 run turtle_coverage coverage_controller
```

## Parameters
### coverage_controller
- `grid_min` (float, default `0.5`)
- `grid_max` (float, default `10.5`)
- `grid_step` (float, default `0.5`)
- `visit_radius` (float, default `0.20`) - actual-path visit threshold
- `goal_tolerance` (float, default `0.15`)
- `linear_speed` (float, default `1.0`)
- `angular_speed` (float, default `2.0`)
- `safety_distance` (float, default `0.90`)
- `clear_distance` (float, default `1.10`)
- `collision_distance` (float, default `0.50`)
- `wait_max_sec` (float, default `3.0`)
- `avoid_step_sec` (float, default `1.0`)
- `avoidance_timeout_sec` (float, default `10.0`)
- `revisit_max_passes` (int, default `3`)
- `control_rate_hz` (float, default `20.0`)
- `metrics_period_sec` (float, default `5.0`)

### obstacle_controller
- `pattern` (string, default `line`; options: `line`, `circle`, `figure8`)
- `linear_speed` (float, default `1.0`)
- `angular_speed` (float, default `0.8`)
- `min_x` / `max_x` / `min_y` / `max_y` (float bounds, defaults `1.0` / `10.0`)
- `control_rate_hz` (float, default `20.0`)

## Behavior / Output Notes
- Periodic metrics log format:
  - `[METRICS] coverage=...% (visited/total) dist_t1=... dist_t2=... collisions=... missed=... state=... revisit_pass=...`
- Final summary includes coverage, distances, collision count, missed targets, failure states, revisit passes, and `result: PASS|FAIL`.
- PASS criteria (per design): 100.00% coverage, 0 collisions, and no unresolved failure states.

## Deviations / Implementation Notes
- No functional deviation from `docs/design.md` intent. Minor implementation details:
  - Startup uses an internal timer-driven phase machine (instead of blocking waits) to remain ROS-friendly while waiting for services/poses.
  - `turtle2` respawn is handled defensively: if spawn reports it already exists, the controller attempts kill+spawn once.
  - Collision hysteresis uses `collision_distance + 0.1` as release margin (matches design).
  - `SENSOR_UNCERTAIN` is recorded once (deduped) to avoid log spam when Turtle 2 pose is temporarily missing.
  - Launch file exposes common parameters as launch arguments; additional node parameters remain configurable via ROS params.

## Tests / Execution Status
- Build: **NOT_RUN** (not executed in this environment/task)
- Runtime test (turtlesim launch): **NOT_RUN** (not executed in this environment/task)
- Lint/tests: **NOT_RUN**

## Compliance Checklist
- FR-01 two turtles: implemented
- FR-02 0.5 grid full-area exploration: implemented
- FR-03 duplicate/unnecessary motion minimization (lawnmower + skip visited): implemented
- FR-04 Turtle 2 dynamic obstacle: implemented
- FR-05 Turtle 1 collision avoidance + failure recording: implemented
- FR-06 missed-area re-exploration (nearest-unvisited revisit passes): implemented
- FR-07 metrics and final summary output: implemented
- No teleport during exploration: enforced by design (no teleport clients used)
