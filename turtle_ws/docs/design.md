# Design: Turtlesim Coverage Exploration (ROS 2 / Python)

## 1. Overview
This design defines a ROS 2 (Python, `ament_python`) turtlesim-based program that satisfies `docs/requirements.md` (FR-01..FR-07).

### 1.1 Assumptions
- Simulator: `turtlesim_node` (default). Coordinate space is approximately `x,y in [0.0, 11.0]`.
- Usable exploration area (wall margin to avoid clamping): `x,y in [0.5, 10.5]`.
- Grid spacing: `0.5` on both axes.
- Target point set: `P = {(0.5 + 0.5*i, 0.5 + 0.5*j) | i,j in {0..20}}` (21 x 21 = **441 target points**). This covers the full usable area at 0.5 intervals (FR-02).
- "Visited" (actual-path based, no teleport): a target point `p` is marked visited only when Turtle 1's live pose satisfies `distance(pose, p) <= VISIT_RADIUS` at some time during motion. `VISIT_RADIUS` default `0.20` m (turtlesim units). Teleport services (`/teleport_*`) are never used during exploration.
- Two turtles total: `turtle1` = explorer, `turtle2` = dynamic obstacle (FR-04/FR-05 role split).
- A single-machine, single-simulator run. Time base is node clock (`rclpy` time).

### 1.2 Goals / Targets
- Coverage: 100% of `P` visited (FR-02, FR-06).
- Collisions: 0 (target). A collision is counted when turtle-to-turtle distance falls below `COLLISION_RADIUS` (see §7).
- Minimize duplicate/unnecessary motion via planned coverage path and visited-state skipping (FR-03).

## 2. Package / Module Structure
Proposed ROS 2 package: `turtle_coverage` (ament_python).

```
turtle_ws/
  docs/
    requirements.md
    design.md
  src/
    turtle_coverage/
      package.xml
      setup.py
      setup.cfg
      resource/turtle_coverage
      launch/
        coverage.launch.py
      turtle_coverage/
        __init__.py
        coverage_controller.py   # main explorer node (Turtle 1) + metrics
        obstacle_controller.py    # dynamic obstacle node (Turtle 2)
        grid.py                  # grid generation, visited map, coverage calc
        planner.py               # lawnmower plan + nearest-unvisited replanning
        safety.py                # distance/collision/avoidance helpers
        params.py                # default parameters/constants
```

Notes:
- `turtlesim` is a runtime dependency (system ROS package). No modification to turtlesim source.
- If the workspace is not yet a ROS 2 src workspace, the developer creates `src/` and the package above; design assumes standard `colcon build` layout.

## 3. Nodes, Responsibilities, Topics, Services

### 3.1 `coverage_controller` (node name: `coverage_controller`)
Primary node. Owns exploration, avoidance, re-exploration, and metrics.

Responsibilities:
- Startup: reset/prepare turtles (FR-01). Optionally call `/clear`. Spawn `turtle2` via `/spawn`. (Default `turtle1` already exists; if missing, spawn it. If a clean start is required, call `/reset` then re-spawn `turtle2`.)
- Build 0.5-grid target set and lawnmower route (FR-02, FR-03).
- Drive Turtle 1 along planned waypoints using pose feedback (closed-loop `cmd_vel`).
- Monitor Turtle 2 pose; perform collision avoidance (FR-05).
- Mark visited targets by actual path proximity; detect missed targets and re-explore (FR-06).
- Track and print metrics (FR-07). Log failure states.

Subscriptions:
- `/turtle1/pose` (`turtlesim/msg/Pose`) - explorer pose feedback.
- `/turtle2/pose` (`turtlesim/msg/Pose`) - obstacle pose for avoidance/collision detection.

Publishers:
- `/turtle1/cmd_vel` (`geometry_msgs/msg/Twist`) - explorer motion commands.
- `/coverage/status` (`std_msgs/msg/String`, optional debug) - human-readable state/metrics snapshots.

Service clients:
- `/spawn` (`turtlesim/srv/Spawn`) - create `turtle2` (and `turtle1` if needed).
- `/kill` (`turtlesim/srv/Kill`) - only for controlled reset scenarios (not used for teleport/cheat; no mid-exploration teleport).
- `/clear` (`std_srvs/srv/Empty`, optional) - clear drawing.
- `/reset` (`std_srvs/srv/Empty`, optional, startup only) - deterministic clean start.

Parameters (defaults in §9):
- `grid_min`, `grid_max`, `grid_step`, `visit_radius`, `linear_speed`, `angular_speed`,
  `goal_tolerance`, `safety_distance`, `collision_distance`, `avoidance_timeout_sec`,
  `revisit_passes`, `control_rate_hz`.

### 3.2 `obstacle_controller` (node name: `obstacle_controller`)
Controls Turtle 2 as a dynamic obstacle (FR-04).

Responsibilities:
- Subscribe to Turtle 2 pose.
- Publish continuous motion pattern within bounds so Turtle 2 moves predictably but dynamically.
- Optionally react to walls by turning (simple patrol), independent of Turtle 1.

Subscriptions:
- `/turtle2/pose` (`turtlesim/msg/Pose`).

Publishers:
- `/turtle2/cmd_vel` (`geometry_msgs/msg/Twist`).

Parameters:
- `pattern` (`line`|`circle`|`figure8`, default `line`), `linear_speed` (default `1.0`), `angular_speed` (default `0.8`), `min_x/max_x/min_y/max_y` bounds.

### 3.3 Launch
`coverage.launch.py` starts:
- `turtlesim_node` (`turtlesim` package).
- `obstacle_controller`.
- `coverage_controller` (after small delay / or it waits for services).

This makes FR-01 reproducible with one command.

## 4. Exploration Strategy (FR-02, FR-03)

### 4.1 Grid Representation
- `GridMap` holds:
  - `targets`: ordered list of all `P` points.
  - `visited`: boolean per point (indexed by `(i,j)`), initially false.
  - `visit_count`: optional int for diagnostics (should remain 0/1 for targets; path may cross but target marked once).
- Coverage `% = visited_count / total_targets * 100`.

### 4.2 Primary Plan: Boustrophedon (Lawnmower)
To minimize duplication (FR-03), generate a boustrophedon path over grid rows:
- Row `j` (y = 0.5 + 0.5*j): traverse x ascending if `j` is even, descending if `j` is odd.
- This yields a single continuous sweep covering every grid point exactly once in plan order, with minimal backtracking (only row transitions).
- Planned path length is near-optimal for full-grid coverage on a regular lattice.

Pseudocode:
```
targets = []
for j in range(21):
    xs = range(21) if j % 2 == 0 else reversed(range(21))
    for i in xs:
        targets.append((0.5+0.5*i, 0.5+0.5*j))
```

### 4.3 Motion Execution (Actual Path)
- Controller tracks a `current_goal` (next unvisited target in plan order).
- Control loop (e.g. 20 Hz):
  1. Read current pose.
  2. Update visited flags for any target within `VISIT_RADIUS` of current pose (marks visited by actual path, including opportunistic passes).
  3. If current goal already visited, advance to next unvisited target (skips duplicates, FR-03).
  4. Compute distance/heading error to goal.
  5. If obstacle risk: run avoidance maneuver (see §6), do not teleport.
  6. Else: apply go-to-goal `cmd_vel` (proportional angular, capped linear).
  7. When within `GOAL_TOLERANCE` of goal, mark visited and advance.

### 4.4 Duplicate/Unnecessary-Move Minimization
- Primary boustrophedon plan has no repeated target visits.
- Skip-any-already-visited rule prevents re-driving to targets visited opportunistically during avoidance detours.
- Linear speed reduced near goal / during turns to avoid overshoot (which would require backtracking).
- Revisit pass (FR-06) uses nearest-unvisited-next heuristic (greedy) to limit travel distance.

## 5. Dynamic Obstacle Behavior (Turtle 2, FR-04)

Default pattern: **horizontal line patrol** (simple, deterministic, creates crossing conflicts).

- Spawn `turtle2` at `(5.5, 5.5, theta=0.0)`.
- Motion:
  - Move forward at constant `linear_speed = 1.0`.
  - When `x > 10.0` or `x < 1.0` (or heading indicates wall approach), rotate 180 degrees (angular command until heading flipped), then continue.
- This makes Turtle 2 cross the coverage lanes repeatedly, exercising avoidance.
- Alternative patterns (configurable): `circle` (`linear=1.0, angular=0.5`), `figure8` (sign-flip angular on period). Default remains `line` for test repeatability.
- Obstacle controller runs independently at 20 Hz; it does not consider Turtle 1 (Turtle 1 is responsible for avoidance).

## 6. Collision Avoidance (Turtle 1, FR-05)

### 6.1 Safety Zones
- `COLLISION_DISTANCE = 0.50` (turtlesim units). If `dist(t1, t2) < COLLISION_DISTANCE`, count a collision event.
- `SAFETY_DISTANCE = 0.90`. If predicted/actual distance < `SAFETY_DISTANCE`, avoidance mode activates.
- `CLEAR_DISTANCE = 1.10` (hysteresis) to exit avoidance mode.

Distance is Euclidean between `/turtle1/pose` and `/turtle2/pose`.

### 6.2 Reactive Avoidance State Machine
States: `GO_TO_GOAL` -> `AVOIDING` -> `WAITING` -> `GO_TO_GOAL` (or `FAILED`).

1. **GO_TO_GOAL**: normal control to current goal.
2. **AVOIDING** (trigger: distance < `SAFETY_DISTANCE`):
   - Stop forward motion (`linear=0`).
   - Compute relative bearing of obstacle. Choose escape turn direction away from obstacle (left/right based on sign of cross product / relative angle).
   - Rotate in place, then move a short "sidestep" arc (`linear=0.5`, angular away) for up to `AVOID_STEP_SEC` (default 1.0 s) while monitoring distance.
   - Do not move toward the obstacle.
3. **WAITING** (if obstacle blocks escape path or remains too close after sidestep):
   - Publish zero velocity. Wait up to `WAIT_MAX_SEC` (default 3.0 s) for obstacle to pass.
   - Re-evaluate every control tick.
4. Resume `GO_TO_GOAL` when distance >= `CLEAR_DISTANCE`.
5. **FAILED (local)**: if avoidance cannot find a safe move for `AVOIDANCE_TIMEOUT_SEC` (default 10 s) for the same goal, mark goal as `blocked_retry_pending`, record failure state `UNSAFE_GOAL:<x,y>`, skip temporarily, and continue with next target. The goal is retried in the FR-06 revisit pass.

### 6.3 Deadlock / Safety Handling
- Hysteresis (`SAFETY` vs `CLEAR`) prevents oscillation.
- Timeout prevents infinite wait.
- Turtle 1 never drives into the safety radius; if obstacle approaches while Turtle 1 is stopped, Turtle 1 remains stopped.
- Wall safety: if avoidance would push Turtle 1 outside `[0.5, 10.5]`, flip escape direction; if both directions unsafe, enter `WAITING`.
- All motion uses `cmd_vel` only (no teleport), satisfying constraint.

## 7. Collision Detection & Metrics (FR-07)

### 7.1 Metrics
- `coverage_percent`: `visited_targets / total_targets * 100.0`.
- `distance_turtle1`: cumulative path length from pose deltas, `sum(sqrt(dx^2+dy^2))` per pose update when moving.
- `distance_turtle2`: same for Turtle 2 (tracked by coverage_controller from `/turtle2/pose` subscription).
- `collision_count`: number of collision events.
- `visited_count`, `total_targets`.
- `missed_targets`: list/count of unvisited targets.
- `failure_states`: list of recorded failures (unsafe/unreachable/timeouts).

### 7.2 Collision Counting
- A "collision event" starts when `dist(t1,t2) < COLLISION_DISTANCE` and previous state was not colliding.
- Event ends when `dist(t1,t2) >= COLLISION_DISTANCE + 0.1` (hysteresis).
- `collision_count` increments on event start (not every tick). This avoids overcounting a continuous contact.
- Each event is logged with timestamp and poses.

### 7.3 Output Format
Printed to ROS logger (`get_logger().info/warn`) and also to stdout summary at end.

Periodic (every 5 s):
```
[METRICS] coverage=82.5% (364/441) dist_t1=123.45 dist_t2=67.89 collisions=0 missed=77 state=EXPLORING
```

Final summary (on completion or fatal failure):
```
=== COVERAGE SUMMARY ===
coverage_percent: 100.00
visited: 441/441
distance_turtle1: 312.40
distance_turtle2: 205.10
collision_count: 0
missed_targets: 0
failure_states: []
result: PASS
========================
```

`result` is `PASS` only when coverage is 100.00% and collision_count is 0 and no unresolved failure states; otherwise `FAIL` (with reasons).

## 8. Re-exploration Logic (FR-06)

### 8.1 Detection of Missed Areas
- Visited map is the source of truth. Any target with `visited == false` is missed.
- Causes of misses: avoidance detour, obstacle blocking, overshoot, timeout skip.

### 8.2 Revisit Pass
Triggered when the primary lawnmower pass completes but `missed_targets > 0`:
1. Build list of unvisited targets.
2. Plan revisit order using **nearest-unvisited** greedy heuristic from Turtle 1 current pose (reduces unnecessary travel vs. full resweep).
3. Execute same go-to-goal + avoidance controller.
4. After each revisit pass, recompute missed list.
5. Repeat up to `REVISIT_MAX_PASSES` (default 3).

### 8.3 Unreachable / Unsafe Handling
- If a target remains unvisited after `REVISIT_MAX_PASSES`, mark `UNREACHABLE_OR_UNSAFE:<x,y>` in `failure_states`.
- If a target is repeatedly blocked by obstacle (> `AVOIDANCE_TIMEOUT_SEC` per attempt, across passes), record `UNSAFE_TEMPORARY` then final `UNREACHABLE_OR_UNSAFE` if unresolved.
- The controller continues attempting remaining missed targets (does not abort the whole run on one bad target).
- Completion state:
  - `COMPLETED_PASS` - 100% covered.
  - `COMPLETED_WITH_FAILURES` - finished revisit passes but some targets unresolved; summary prints failures.

## 9. Concrete Implementation Notes

### 9.1 Suggested Defaults (parameters)
```python
GRID_MIN = 0.5
GRID_MAX = 10.5
GRID_STEP = 0.5
VISIT_RADIUS = 0.20        # actual-path visit threshold
GOAL_TOLERANCE = 0.15      # waypoint arrival tolerance (<= VISIT_RADIUS)
LINEAR_SPEED = 1.0         # turtle1 max
ANGULAR_SPEED = 2.0        # turtle1 max
SLOW_DISTANCE = 0.5        # slow down when close to goal
SAFETY_DISTANCE = 0.90
CLEAR_DISTANCE = 1.10
COLLISION_DISTANCE = 0.50
WAIT_MAX_SEC = 3.0
AVOID_STEP_SEC = 1.0
AVOIDANCE_TIMEOUT_SEC = 10.0
REVISIT_MAX_PASSES = 3
CONTROL_RATE_HZ = 20.0
METRICS_PERIOD_SEC = 5.0
OBSTACLE_LINEAR_SPEED = 1.0
OBSTACLE_ANGULAR_SPEED = 0.8
OBSTACLE_PATTERN = "line"
```

### 9.2 Go-to-Goal Control (Turtle 1)
- `dx, dy = goal.x - pose.x, goal.y - pose.y`
- `dist = hypot(dx, dy)`, `target_yaw = atan2(dy, dx)`
- `yaw_err = normalize_angle(target_yaw - pose.theta)`
- If `abs(yaw_err) > 0.25 rad`: rotate in place (`linear=0`, `angular=clamp(k_ang*yaw_err, ±ANGULAR_SPEED)`, `k_ang=4.0`).
- Else: `linear = clamp(k_lin*dist, 0.0, min(LINEAR_SPEED, dist*SLOW_GAIN))`, `angular = clamp(k_ang*yaw_err, ±ANGULAR_SPEED)`.
- Publish zero twist on arrival/stop.

### 9.3 Obstacle Patrol (Turtle 2)
- Line patrol state machine: `FORWARD` / `TURNING`.
- In `FORWARD`: publish constant linear. If near bound (`x < 1.0` or `x > 10.0`), switch to `TURNING`.
- In `TURNING`: publish angular until heading reversed (~pi delta), then `FORWARD`.
- Keeps motion bounded and continuous (FR-04).

### 9.4 Startup / Spawn Sequence (FR-01)
1. Wait for `/spawn` service.
2. Call `/reset` (optional but recommended for deterministic pose of turtle1 at 5.544,5.544). Wait briefly for services to return.
3. Spawn `turtle2`: `name='turtle2', x=5.5, y=5.5, theta=0.0`.
4. Confirm both `/turtle1/pose` and `/turtle2/pose` are being received before starting motion.
5. Do not call teleport services after exploration starts.

### 9.5 Data Structures (suggested)
```python
@dataclass
class GridPoint:
    i: int; j: int; x: float; y: float; visited: bool = False

class CoverageState(Enum):
    INIT, EXPLORING, AVOIDING, WAITING, REVISITING, COMPLETED_PASS, COMPLETED_WITH_FAILURES
```

### 9.6 Edge Cases
- **Pose not yet received**: do not move; log warning once.
- **Obstacle pose missing**: treat as no-obstacle but log; do not claim collision-free certainty (record `SENSOR_UNCERTAIN`).
- **Turtle near wall**: clamp commanded goal approach; avoid escape turns that drive out of bounds.
- **Overshoot**: visited is based on proximity during path, so overshoot still counts if it passed within radius; next goal selection skips visited.
- **Zero-velocity stall**: if pose does not change for `STALL_SEC` while commanding motion, log `STALL` and attempt small recovery turn.

### 9.7 Package Manifest Dependencies (minimum)
`package.xml`:
- `rclpy`
- `geometry_msgs`
- `turtlesim`
- `std_srvs`
- `std_msgs` (optional status)

`setup.py` entry points:
- `coverage_controller = turtle_coverage.coverage_controller:main`
- `obstacle_controller = turtle_coverage.obstacle_controller:main`

## 10. Failure States and Logging
All failures recorded in-memory and emitted via ROS logger.

| Code | Condition | Action |
|---|---|---|
| `SPAWN_FAILED` | /spawn unavailable or returns error | Abort with FAIL summary |
| `POSE_TIMEOUT` | no pose after startup timeout | Abort with FAIL summary |
| `SENSOR_UNCERTAIN` | missing obstacle pose during run | Continue, flag in summary |
| `UNSAFE_GOAL` | goal blocked by obstacle beyond timeout | Skip, retry in revisit pass |
| `UNREACHABLE_OR_UNSAFE` | goal still unvisited after revisit passes | Record, continue others, final FAIL |
| `STALL` | commanded motion but no pose delta | Recovery maneuver; escalate if persistent |
| `WALL_RISK` | escape would exit bounds | Alternate escape/wait |

Logging levels: INFO for state/metrics, WARN for retries/unsafe, ERROR for abort/final unresolved failures.

## 11. Acceptance / Test Criteria Mapping

| Requirement | Design element | Acceptance check |
|---|---|---|
| FR-01 | Startup spawn sequence creates/ensures `turtle1` and spawns `turtle2` via `/spawn` | Both `/turtle1/pose` and `/turtle2/pose` exist; two turtles visible |
| FR-02 | 0.5-step grid over `[0.5,10.5]x[0.5,10.5]` (441 points), lawnmower plan | Grid generator produces 441 points; visited map covers full grid |
| FR-03 | Boustrophedon order + skip-already-visited + nearest-unvisited revisit | No duplicate planned targets in primary pass; path length reasonable; no forced re-drive of visited cells |
| FR-04 | `obstacle_controller` moves `turtle2` on patrol pattern via `cmd_vel` | Turtle 2 pose changes continuously within bounds during run |
| FR-05 | Reactive avoidance state machine with safety distance/hysteresis | `collision_count == 0` in summary; Turtle 1 stops/deflects when Turtle 2 is near |
| FR-06 | Missed-target detection + nearest-unvisited revisit passes (max 3) | Any unvisited targets after pass 1 are scheduled for revisit; final missed reported |
| FR-07 | Metrics collector prints periodic and final summary (coverage, distances, collisions) | Console/log shows periodic `[METRICS]` and final `COVERAGE SUMMARY` with required fields |

### Test Scenarios (manual / NOT_RUN unless executed)
- **T1 Happy path**: launch, let run to completion. Expect coverage 100.00%, collisions 0. (NOT_RUN)
- **T2 Obstacle crossing**: observe Turtle 2 crossing Turtle 1 path; Turtle 1 pauses/deflects. (NOT_RUN)
- **T3 Revisit**: force a miss (e.g., high obstacle speed) and confirm missed count drops in revisit pass. (NOT_RUN)
- **T4 Determinism check**: repeat run 3 times; coverage reaches 100% and no collisions. (NOT_RUN)
- **T5 Failure logging**: block area (simulate by making obstacle stationary at target) and confirm `UNREACHABLE_OR_UNSAFE` recorded. (NOT_RUN)

## 12. Known Limits / Risks
- Turtlesim has no true physics collision; "collision" is geometric proximity, which matches the observable requirement.
- Reactive avoidance is local (not global optimal); rare deadlocks are handled by timeout+revisit but may leave unresolved targets in pathological cases.
- High speeds can cause overshoot; defaults are conservative. Tune `LINEAR_SPEED`/`VISIT_RADIUS` together.
- The 0.5 margin excludes the extreme border `[0,0.5)` and `(10.5,11]`; this is intentional to avoid wall clamp. If strict 0..11 edge coverage is required, set `GRID_MIN=0.0, GRID_MAX=11.0` and reduce speed near walls.

## 13. Handoff Checklist for Developer
- [ ] Create `src/turtle_coverage` ament_python package with entry points above.
- [ ] Implement `grid.py` (441-point generation, visited map, coverage percent).
- [ ] Implement `planner.py` (boustrophedon generator, nearest-unvisited selector).
- [ ] Implement `safety.py` (distance, collision event tracker, avoidance decision).
- [ ] Implement `coverage_controller.py` (spawn, control loop state machine, metrics, summary).
- [ ] Implement `obstacle_controller.py` (patrol state machine).
- [ ] Add `launch/coverage.launch.py`.
- [ ] Verify with `colcon build` and manual run (`NOT_RUN` in this design phase).
- [ ] Confirm final summary fields map to FR-07.
