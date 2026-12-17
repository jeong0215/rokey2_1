# Review Report: turtle_coverage

## 1. Scope
- Role: independent review (no implementation code modified).
- Reviewed inputs:
  - `docs/requirements.md`
  - `docs/design.md`
  - `docs/implementation.md`
  - `docs/test_report.md`
  - Source: `src/turtle_coverage/package.xml`, `setup.py`, `setup.cfg`, `launch/coverage.launch.py`, `turtle_coverage/params.py`, `grid.py`, `planner.py`, `safety.py`, `obstacle_controller.py`, `coverage_controller.py`, `__init__.py`
- Method: static/code inspection against requirements + consistency check across docs/code. No build/runtime execution performed in this review session.
- Runtime status: **NOT_RUN** (no `colcon build`, no `ros2 launch`, no turtlesim runtime). Runtime-dependent claims are marked NOT_RUN.

## 2. Requirements Assessment (FR-01 ~ FR-07)

| FR | Result | Evidence | Notes |
|---|---|---|---|
| FR-01 두 터틀을 생성한다 | **PARTIAL (Static PASS / Runtime NOT_RUN)** | `coverage_controller.py`: waits for `/spawn` (`_begin_startup`/`_startup_step`), calls `/reset` (`Empty`) then spawns `turtle2` at `(5.5,5.5,0.0)` via `Spawn` (`_spawn_turtle2`, defaults in `params.py` `TURTLE2_SPAWN_*`). Handles "already exists" with kill+respawn (`_on_spawn_turtle2_done`, `_kill_and_respawn_turtle2`). Waits for both `/turtle1/pose` and `/turtle2/pose` before motion (`_startup_step` wait_poses). `launch/coverage.launch.py` starts `turtlesim_node`, `obstacle_controller`, `coverage_controller`. `package.xml/setup.py` expose entry points. | Actual spawn/two-turtle presence in turtlesim not observed. Startup is async/timer-driven (reasonable) but service future errors only logged for some paths. |
| FR-02 X, Y 0.5 간격으로 전체 목표 영역을 탐색한다 | **PARTIAL (Static PASS / Runtime NOT_RUN)** | `grid.py`: inclusive grid generation over `grid_min..grid_max` step `grid_step` (`_build`), defaults `0.5..10.5`, step `0.5` (`params.py`) => 21x21=441 targets. `mark_visited_by_pose()` marks targets within `visit_radius` (default 0.20) of actual pose; called from `_on_t1_pose()` on every pose update. No teleport service clients used anywhere in package (`grep` evidence / code inspection). | "전체 목표 영역" is implemented as usable area `[0.5,10.5]` (matches design assumption, avoids wall clamp) not absolute turtlesim border `[0,11]`. Runtime full traversal/coverage not observed. |
| FR-03 중복 경로 및 불필요한 이동을 최소화한다 | **PARTIAL (Static PASS / Runtime NOT_RUN)** | `planner.py`: `boustrophedon_path()` generates lawnmower order alternating rows. `current_goal()`/`_advance_*_past_visited()` skips already-visited targets. `coverage_controller.py` also skips visited current goals (`_control_loop`) and marks goals visited on arrival/proximity. Revisit uses nearest-unvisited greedy (`_order_nearest`, `start_revisit`). Motion slows near goal/obstacle and aligns yaw before driving (`_do_go_to_goal`). | Minimization is heuristic, not proven optimal. No runtime metric for duplicate distance. Primary-pass temporary skip (`skip_current_temporarily` advances index) defers missed cells to revisit pass (acceptable) but can add backtracking. |
| FR-04 Turtle 2는 동적 장애물로 이동한다 | **PARTIAL (Static PASS / Runtime NOT_RUN)** | `obstacle_controller.py`: subscribes `/turtle2/pose`, publishes `/turtle2/cmd_vel` on timer; line patrol default with bound checks and 180° turn state machine (`FORWARD/TURNING`), also supports `circle` and `figure8`. `launch/coverage.launch.py` passes pattern/speed params and starts node. | Actual continuous motion in turtlesim not observed. Obstacle starts before turtle2 is spawned (timer delay 1s vs spawn by coverage controller) but safely no-ops until pose/cmd target exists. |
| FR-05 Turtle 1은 충돌을 회피한다 | **PARTIAL (Static PASS / Runtime NOT_RUN)** | `coverage_controller.py`: computes obstacle distance from live poses (`_obstacle_distance`), enters `AVOIDING` when `< safety_distance` (`_control_loop`), rotates to escape heading then sidesteps (`_do_avoidance`), waits when too close/blocked (`_enter_waiting`/`_do_waiting`), exits on `clear_distance` hysteresis. `safety.py` `escape_heading()` chooses side away from obstacle with wall/bounds scoring. Wall safety clamps commanded motion (`_apply_wall_safety`). Timeout records `UNSAFE_GOAL` and defers (`_handle_avoidance_timeout`). Collision event tracker exists for detection/logging (`CollisionTracker`). | Avoidance is reactive/local only; no guarantee of 0 collisions under all obstacle motions. No runtime collision-free demonstration. See defect/risk section for revisit-loop edge case and escape staleness. |
| FR-06 미탐색 영역을 재탐색한다 | **PARTIAL (Static PASS / Runtime NOT_RUN)** | `grid.py` tracks visited/missed (`missed_targets`). `coverage_controller.py` on plan exhaustion starts nearest-unvisited revisit pass (`_start_revisit_pass`), repeats up to `revisit_max_passes` (default 3), records unresolved `UNREACHABLE_OR_UNSAFE` and completes with failures if missed remain (`_handle_plan_exhausted`). | Runtime revisit behavior not observed. Blocked-goal cycling in revisit mode can prevent pass exhaustion (see Risk #1). |
| FR-07 탐색률, 이동 거리, 충돌 횟수를 출력한다 | **PARTIAL (Static PASS / Runtime NOT_RUN)** | `coverage_controller.py`: accumulates `distance_t1/t2` from pose deltas (`_on_t1_pose/_on_t2_pose`), uses `CollisionTracker` for hysteresis collision event count, computes coverage via `GridMap.snapshot()`. Logs periodic `[METRICS] ... coverage/dist_t1/dist_t2/collisions/missed/state...` (`_log_metrics`) and prints final `=== COVERAGE SUMMARY ===` with required fields plus result/failures (`_print_summary`, also `print()` to stdout). `safety.py` collision hysteresis confirmed by test report smoke check. | No captured runtime console/log output. Metric correctness under real ROS timing/reset edge cases not verified. |

## 3. Constraint Compliance

| Constraint (requirements.md) | Result | Evidence |
|---|---|---|
| 모든 좌표를 개별 목적지로 지정할 필요는 없다 | **PASS** | Grid/planner generate targets programmatically (`grid.py` `_build`, `planner.py` `boustrophedon_path`); no hardcoded 441-point list. |
| 탐색 중 순간이동 금지, 실제 경로로 방문 판단 | **PASS (Static)** | No `teleport` client/API usage in source. Motion uses `/turtle1/cmd_vel` (`Twist`) only. Visit marking is pose-proximity in `_on_t1_pose()` -> `GridMap.mark_visited_by_pose()` (actual path). `/reset` and `/spawn` are startup-only setup calls (`_startup_step`) before exploration begins. |
| 안전한 이동이 불가능하면 실패 상태 기록 | **PASS (Static)** | `UNSAFE_GOAL` recorded on avoidance timeout (`_handle_avoidance_timeout`), `UNREACHABLE_OR_UNSAFE` recorded for unresolved missed targets after revisit passes (`_handle_plan_exhausted`), other failures recorded (`SPAWN_FAILED`, `POSE_TIMEOUT`, `SENSOR_UNCERTAIN`, `STALL`) via `_record_failure`. Summary prints `failure_states`. |

## 4. Target Assessment (탐색률 100%, 충돌 0회)

- **Target: 100% coverage / 0 collision** - **NOT VERIFIED (Runtime NOT_RUN)**.
- Static support for target:
  - Full grid definition covers 441 points (`0.5..10.5` step `0.5`) and revisit passes are implemented.
  - Collision avoidance + collision event counting are implemented.
  - Final PASS condition in code requires `missed==0`, `collision_count==0`, no unresolved failures, and `pct>=100.0` (`_print_summary`).
- Why not verified:
  - No live turtlesim run was executed in this review; `docs/test_report.md` also marks build/launch/runtime scenarios NOT_RUN.
  - Reactive local avoidance cannot be proven sufficient for all dynamic obstacle encounters; deadlock/pathological cases remain possible.

## 5. Code Quality / Risks / Defects

### Findings (by severity)

1. **High - Revisit blocked-goal loop can become non-terminating (FR-06/target risk)**
   - Evidence: `planner.py` `skip_current_temporarily()` (revisit mode) pops current goal and appends it to end, then advances past visited; it never exhausts the list. `coverage_controller.py` `_handle_avoidance_timeout()` in revisit mode calls `skip_current_temporarily()` and resets avoidance timers/state, then control continues. `_start_revisit_pass()` is only called when a plan is exhausted.
   - Impact: a repeatedly blocked unvisited target can cycle forever (timeout -> skip to end -> timeout...), preventing completion/summary or burning runtime indefinitely. This directly threatens "안전한 이동이 불가능하면 실패 상태 기록" completion behavior and the 100%/0-collision target.
   - Recommendation: track per-target/per-pass attempt count or timeout budget; after limit mark `UNREACHABLE_OR_UNSAFE` and remove from active revisit list (or force revisit pass completion).

2. **Medium - Escape maneuver can be stale against a moving obstacle (FR-05 risk)**
   - Evidence: `_enter_avoidance()` computes escape heading once; `_do_avoidance()` keeps using it during rotate/step unless wait retry recomputes. Obstacle (`turtle2`) moves continuously.
   - Impact: turtle1 may sidestep into a new obstacle position; collision still possible though counted.
   - Recommendation: recompute escape heading periodically (e.g., each control tick or phase transition) and re-check predicted distance before linear step.

3. **Medium - Startup failure handling is incomplete for reset/spawn RPC errors (FR-01 robustness)**
   - Evidence: `_startup_step()` starts async reset then waits for `wait_reset` phase; `_on_reset_done()` only logs and moves to `spawn_turtle2` but does not explicitly handle reset future timeout. Spawn failure sets failure/FAIL in some paths, but "already exists" kill+respawn path has no final timeout guard if second spawn never completes and poses never arrive except generic pose timeout.
   - Impact: startup may hang until pose timeout (or be unclear) in some service-failure modes.
   - Recommendation: add explicit startup state timeout/failure transitions for reset/spawn futures and max respawn attempts.

4. **Low - Distance metric can overcount on pose discontinuities (FR-07 accuracy)**
   - Evidence: `_on_t1_pose/_on_t2_pose` add any pose delta `> 1e-4` to cumulative distance. Startup uses `/reset` (world reset) before exploration; reconnect/restart scenarios could create jumps.
   - Impact: reported distance may be slightly inflated; does not affect coverage/collision pass criteria.
   - Recommendation: ignore first sample after reset/spawn, or clamp per-tick delta by max feasible speed * dt.

5. **Low - Avoidance rotate phase publishes angular command without wall-safety clamp (FR-05 edge case)**
   - Evidence: `_do_avoidance()` rotate branch publishes twist directly; step branch applies `_apply_wall_safety()`. Rotation in place is low risk, but state is less consistently guarded.
   - Impact: minimal; linear motion is zero during rotate. Main wall-risk is during step (already handled).
   - Recommendation: apply wall-safety/pose sanity checks uniformly before publish.

6. **Low - Minor design/doc inconsistency (not functional)**
   - Evidence: design mentions optional `/coverage/status` publisher (`docs/design.md` §3.1) but implementation does not publish it. Implementation adds dedupe for `SENSOR_UNCERTAIN` and timer-driven startup details not fully described in design.
   - Impact: no FR failure; small documentation drift.
   - Recommendation: update design/implementation docs to match final behavior.

### Positive observations
- Clear module split matches design (`grid/planner/safety/controllers/launch/params`).
- Actual-path visit rule is implemented at pose callback (matches "실제 경로로 방문 판단").
- No teleport usage in exploration code.
- Collision counting uses hysteresis (avoids per-tick overcounting).
- Final summary includes required FR-07 metrics and explicit PASS/FAIL rule.

## 6. Test Evidence Reviewed
- `docs/test_report.md` reports static checks PASS (structure, py_compile, compileall, manifest, grid/planner/safety smoke checks) and explicitly marks build/runtime tests NOT_RUN.
- I did not re-run tests/build/runtime; this review is based on source inspection and provided report.

## 7. Final Verdict
- **VERDICT: REWORK** (runtime not verified, and at least one high-severity logic risk can block completion).

### Required before approval
1. Fix revisit blocked-target non-termination (Risk #1) with bounded retry/failure transition.
2. Run runtime verification in ROS2+turtlesim and capture evidence (`[METRICS]` logs + final `=== COVERAGE SUMMARY ===`) for at least: normal run, obstacle-crossing avoidance, forced-miss revisit, and blocked-target failure case.
3. Confirm target claim with evidence: `coverage_percent=100.00` and `collision_count=0` (or document actual results).

### Approval condition
- Approve (APPROVED) only after runtime evidence confirms FR-01..FR-07 behavior and target/constraints are met, and the revisit-loop defect is resolved.
