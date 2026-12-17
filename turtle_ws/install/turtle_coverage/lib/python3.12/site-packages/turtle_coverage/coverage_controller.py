"""Coverage exploration controller for turtle1 (FR-01..FR-07)."""

from __future__ import annotations

import math
import time
from dataclasses import dataclass
from enum import Enum
from typing import List, Optional, Tuple

import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node
from std_srvs.srv import Empty
from turtlesim.msg import Pose
from turtlesim.srv import Kill, Spawn

from . import params
from .grid import GridMap, GridPoint
from .planner import CoveragePlanner
from .safety import (
    CollisionTracker,
    clamp,
    distance,
    escape_heading,
    normalize_angle,
)


class RunState(Enum):
    INIT = 'INIT'
    EXPLORING = 'EXPLORING'
    AVOIDING = 'AVOIDING'
    WAITING = 'WAITING'
    REVISITING = 'REVISITING'
    COMPLETED_PASS = 'COMPLETED_PASS'
    COMPLETED_WITH_FAILURES = 'COMPLETED_WITH_FAILURES'
    FAILED = 'FAILED'


@dataclass
class Pose2D:
    x: float
    y: float
    theta: float


class CoverageController(Node):
    """Drives turtle1 to cover the full grid while avoiding turtle2."""

    def __init__(self) -> None:
        super().__init__('coverage_controller')

        # Parameters
        self.declare_parameter('grid_min', params.GRID_MIN)
        self.declare_parameter('grid_max', params.GRID_MAX)
        self.declare_parameter('grid_step', params.GRID_STEP)
        self.declare_parameter('visit_radius', params.VISIT_RADIUS)
        self.declare_parameter('goal_tolerance', params.GOAL_TOLERANCE)
        self.declare_parameter('linear_speed', params.LINEAR_SPEED)
        self.declare_parameter('angular_speed', params.ANGULAR_SPEED)
        self.declare_parameter('safety_distance', params.SAFETY_DISTANCE)
        self.declare_parameter('clear_distance', params.CLEAR_DISTANCE)
        self.declare_parameter('collision_distance', params.COLLISION_DISTANCE)
        self.declare_parameter('wait_max_sec', params.WAIT_MAX_SEC)
        self.declare_parameter('avoid_step_sec', params.AVOID_STEP_SEC)
        self.declare_parameter('avoidance_timeout_sec', params.AVOIDANCE_TIMEOUT_SEC)
        self.declare_parameter('revisit_max_passes', params.REVISIT_MAX_PASSES)
        self.declare_parameter('control_rate_hz', params.CONTROL_RATE_HZ)
        self.declare_parameter('metrics_period_sec', params.METRICS_PERIOD_SEC)

        self.grid_min = float(self.get_parameter('grid_min').value)
        self.grid_max = float(self.get_parameter('grid_max').value)
        self.grid_step = float(self.get_parameter('grid_step').value)
        self.visit_radius = float(self.get_parameter('visit_radius').value)
        self.goal_tolerance = float(self.get_parameter('goal_tolerance').value)
        self.linear_speed = float(self.get_parameter('linear_speed').value)
        self.angular_speed = float(self.get_parameter('angular_speed').value)
        self.safety_distance = float(self.get_parameter('safety_distance').value)
        self.clear_distance = float(self.get_parameter('clear_distance').value)
        self.collision_distance = float(self.get_parameter('collision_distance').value)
        self.wait_max_sec = float(self.get_parameter('wait_max_sec').value)
        self.avoid_step_sec = float(self.get_parameter('avoid_step_sec').value)
        self.avoidance_timeout_sec = float(self.get_parameter('avoidance_timeout_sec').value)
        self.revisit_max_passes = int(self.get_parameter('revisit_max_passes').value)
        self.rate_hz = float(self.get_parameter('control_rate_hz').value)
        self.metrics_period_sec = float(self.get_parameter('metrics_period_sec').value)

        # Core components
        self.grid = GridMap(self.grid_min, self.grid_max, self.grid_step, self.visit_radius)
        self.planner = CoveragePlanner(self.grid)
        self.collision_tracker = CollisionTracker(self.collision_distance)

        # State
        self.state = RunState.INIT
        self.t1_pose: Optional[Pose2D] = None
        self.t2_pose: Optional[Pose2D] = None
        self._last_t1_pose: Optional[Pose2D] = None
        self._last_t2_pose: Optional[Pose2D] = None
        self.distance_t1 = 0.0
        self.distance_t2 = 0.0
        self.failure_states: List[str] = []
        self._failure_set = set()
        self._current_goal: Optional[GridPoint] = None
        self._avoid_started_at: Optional[float] = None
        self._wait_started_at: Optional[float] = None
        self._avoid_phase = 'rotate'  # rotate | step
        self._avoid_phase_started_at: Optional[float] = None
        self._escape_heading: Optional[float] = None
        self._revisit_pass_count = 0
        self._last_metrics_time = 0.0
        self._last_progress_time = time.monotonic()
        self._last_pose_time_t1: Optional[float] = None
        self._last_pose_time_t2: Optional[float] = None
        self._stall_started_at: Optional[float] = None
        self._startup_complete = False
        self._startup_begun_at = time.monotonic()
        self._summary_printed = False

        # ROS interfaces
        self.cmd_pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.create_subscription(Pose, '/turtle1/pose', self._on_t1_pose, 10)
        self.create_subscription(Pose, '/turtle2/pose', self._on_t2_pose, 10)

        self.spawn_client = self.create_client(Spawn, '/spawn')
        self.kill_client = self.create_client(Kill, '/kill')
        self.reset_client = self.create_client(Empty, '/reset')
        self.clear_client = self.create_client(Empty, '/clear')

        self.control_timer = self.create_timer(1.0 / max(self.rate_hz, 1.0), self._control_loop)

        self.get_logger().info(
            f'Coverage controller initialized. targets={self.grid.total_targets} '
            f'(grid {self.grid_min}..{self.grid_max} step {self.grid_step}, visit_radius={self.visit_radius})'
        )
        self._begin_startup()

    # ---------------------- Startup / FR-01 ----------------------
    def _begin_startup(self) -> None:
        self.get_logger().info('Startup: waiting for turtlesim services...')
        # Non-blocking-ish: use timers/futures via polling in control loop would be complex;
        # we do a short synchronous wait with rclpy.spin_until_future_complete from callbacks is unsafe.
        # Instead schedule startup steps with one-shot timers.
        self._startup_timer = self.create_timer(0.5, self._startup_step)
        self._startup_phase = 'wait_spawn'

    def _startup_step(self) -> None:
        if self._startup_complete or self.state == RunState.FAILED:
            return
        now = time.monotonic()
        if now - self._startup_begun_at > params.SERVICE_WAIT_SEC and self._startup_phase in ('wait_spawn',):
            self._record_failure('SPAWN_FAILED', 'Timed out waiting for /spawn service')
            self._fail('Spawn service unavailable')
            return

        if self._startup_phase == 'wait_spawn':
            if not self.spawn_client.service_is_ready():
                self.get_logger().info('Waiting for /spawn service...', throttle_duration_sec=2.0)
                return
            self._startup_phase = 'reset'
            self.get_logger().info('Calling /reset for deterministic start (turtle1 pose).')
            if self.reset_client.service_is_ready():
                future = self.reset_client.call_async(Empty.Request())
                future.add_done_callback(self._on_reset_done)
                self._startup_phase = 'wait_reset'
            else:
                # reset not available, continue to spawn turtle2
                self._startup_phase = 'spawn_turtle2'
            return

        if self._startup_phase == 'spawn_turtle2':
            # Ensure turtle2 exists. If exists, kill and respawn for determinism.
            self._spawn_turtle2()
            self._startup_phase = 'wait_poses'
            return

        if self._startup_phase == 'wait_poses':
            if self.t1_pose is not None and self.t2_pose is not None:
                self._startup_complete = True
                self._current_goal = self.planner.current_goal()
                self.state = RunState.EXPLORING
                self._last_progress_time = time.monotonic()
                self.get_logger().info(
                    f'Startup complete. turtle1=({self.t1_pose.x:.2f},{self.t1_pose.y:.2f}) '
                    f'turtle2=({self.t2_pose.x:.2f},{self.t2_pose.y:.2f}). '
                    f'Starting exploration toward {self._goal_str(self._current_goal)}'
                )
                if self._startup_timer is not None:
                    self._startup_timer.cancel()
            else:
                elapsed = now - self._startup_begun_at
                if elapsed > params.STARTUP_POSE_TIMEOUT_SEC:
                    missing = []
                    if self.t1_pose is None:
                        missing.append('turtle1')
                    if self.t2_pose is None:
                        missing.append('turtle2')
                    self._record_failure('POSE_TIMEOUT', f'Missing poses: {missing}')
                    self._fail(f'Pose timeout for {missing}')
                else:
                    self.get_logger().info('Waiting for turtle poses...', throttle_duration_sec=2.0)

    def _on_reset_done(self, future) -> None:
        try:
            future.result()
            self.get_logger().info('/reset complete.')
        except Exception as exc:  # noqa: BLE001
            self.get_logger().warn(f'/reset failed or unavailable: {exc}. Continuing without reset.')
        # After reset, turtle2 will not exist (reset recreates only turtle1). Spawn turtle2.
        self._startup_phase = 'spawn_turtle2'

    def _spawn_turtle2(self) -> None:
        req = Spawn.Request()
        req.x = float(params.TURTLE2_SPAWN_X)
        req.y = float(params.TURTLE2_SPAWN_Y)
        req.theta = float(params.TURTLE2_SPAWN_THETA)
        req.name = 'turtle2'
        if not self.spawn_client.service_is_ready():
            self._record_failure('SPAWN_FAILED', '/spawn service not ready when spawning turtle2')
            self._fail('Cannot spawn turtle2')
            return
        future = self.spawn_client.call_async(req)
        future.add_done_callback(self._on_spawn_turtle2_done)

    def _on_spawn_turtle2_done(self, future) -> None:
        try:
            resp = future.result()
            self.get_logger().info(f"Spawned turtle: {resp.name}")
        except Exception as exc:  # noqa: BLE001
            # If turtle2 already exists, try kill+spawn once.
            msg = str(exc)
            if 'already' in msg.lower() or 'exists' in msg.lower():
                self.get_logger().warn('turtle2 already exists; attempting kill+respawn.')
                self._kill_and_respawn_turtle2()
                return
            self._record_failure('SPAWN_FAILED', f'Failed to spawn turtle2: {exc}')
            self.get_logger().error(f'Failed to spawn turtle2: {exc}')

    def _kill_and_respawn_turtle2(self) -> None:
        if not self.kill_client.service_is_ready():
            self.get_logger().warn('Kill service not ready; continuing with existing turtle2.')
            return
        req = Kill.Request()
        req.name = 'turtle2'
        future = self.kill_client.call_async(req)

        def _after_kill(fut) -> None:
            try:
                fut.result()
                self.get_logger().info('Killed existing turtle2, respawning.')
            except Exception as exc:  # noqa: BLE001
                self.get_logger().warn(f'Kill turtle2 failed: {exc}; trying spawn anyway.')
            # spawn again
            req2 = Spawn.Request()
            req2.x = float(params.TURTLE2_SPAWN_X)
            req2.y = float(params.TURTLE2_SPAWN_Y)
            req2.theta = float(params.TURTLE2_SPAWN_THETA)
            req2.name = 'turtle2'
            f2 = self.spawn_client.call_async(req2)
            f2.add_done_callback(self._on_spawn_turtle2_done)

        future.add_done_callback(_after_kill)

    # ---------------------- Pose callbacks ----------------------
    def _on_t1_pose(self, msg: Pose) -> None:
        new_pose = Pose2D(float(msg.x), float(msg.y), float(msg.theta))
        if self._last_t1_pose is not None:
            dx = new_pose.x - self._last_t1_pose.x
            dy = new_pose.y - self._last_t1_pose.y
            step = math.hypot(dx, dy)
            # Ignore tiny noise; accumulate actual path distance.
            if step > 1e-4:
                self.distance_t1 += step
        self._last_t1_pose = new_pose
        self.t1_pose = new_pose
        self._last_pose_time_t1 = time.monotonic()
        # Actual-path visit detection (FR-02/constraint): mark when pose is within radius.
        newly = self.grid.mark_visited_by_pose(new_pose.x, new_pose.y)
        if newly > 0:
            self._last_progress_time = time.monotonic()

    def _on_t2_pose(self, msg: Pose) -> None:
        new_pose = Pose2D(float(msg.x), float(msg.y), float(msg.theta))
        if self._last_t2_pose is not None:
            dx = new_pose.x - self._last_t2_pose.x
            dy = new_pose.y - self._last_t2_pose.y
            step = math.hypot(dx, dy)
            if step > 1e-4:
                self.distance_t2 += step
        self._last_t2_pose = new_pose
        self.t2_pose = new_pose
        self._last_pose_time_t2 = time.monotonic()

    # ---------------------- Control loop ----------------------
    def _control_loop(self) -> None:
        if self.state == RunState.FAILED:
            return
        if not self._startup_complete:
            return
        if self.t1_pose is None:
            self.get_logger().warn('No turtle1 pose; skipping control tick.', throttle_duration_sec=2.0)
            return

        # Collision detection (FR-07)
        self._update_collision()

        # Periodic metrics
        now = time.monotonic()
        if now - self._last_metrics_time >= self.metrics_period_sec:
            self._last_metrics_time = now
            self._log_metrics()

        # Terminal states
        if self.state in (RunState.COMPLETED_PASS, RunState.COMPLETED_WITH_FAILURES):
            self._publish_stop()
            return

        # If obstacle pose missing, record uncertainty once but continue.
        if self.t2_pose is None:
            self._record_failure('SENSOR_UNCERTAIN', 'turtle2 pose not received; collision safety uncertain')
            # continue without avoidance

        # Ensure current goal exists
        if self._current_goal is None:
            self._current_goal = self.planner.current_goal()
        if self._current_goal is None:
            self._handle_plan_exhausted()
            return

        # Skip already visited goals (opportunistic visits / duplicates) (FR-03)
        if self._current_goal.visited:
            self._advance_goal()
            if self._current_goal is None:
                self._handle_plan_exhausted()
                return

        # Check obstacle proximity
        obstacle_dist = self._obstacle_distance()
        if obstacle_dist is not None:
            if obstacle_dist < self.safety_distance and self.state in (RunState.EXPLORING, RunState.REVISITING):
                self._enter_avoidance()
            elif obstacle_dist < self.safety_distance and self.state in (RunState.AVOIDING, RunState.WAITING):
                # stay in avoidance handling below
                pass
            elif obstacle_dist >= self.clear_distance and self.state in (RunState.AVOIDING, RunState.WAITING):
                self._exit_avoidance_to_goal()

        # State-specific behavior
        if self.state in (RunState.EXPLORING, RunState.REVISITING):
            self._do_go_to_goal()
        elif self.state == RunState.AVOIDING:
            self._do_avoidance()
        elif self.state == RunState.WAITING:
            self._do_waiting()

    def _obstacle_distance(self) -> Optional[float]:
        if self.t1_pose is None or self.t2_pose is None:
            return None
        return distance(self.t1_pose.x, self.t1_pose.y, self.t2_pose.x, self.t2_pose.y)

    def _update_collision(self) -> None:
        if self.t1_pose is None or self.t2_pose is None:
            return
        dist = distance(self.t1_pose.x, self.t1_pose.y, self.t2_pose.x, self.t2_pose.y)
        now = self.get_clock().now().nanoseconds / 1e9
        started = self.collision_tracker.update(
            dist,
            now,
            (self.t1_pose.x, self.t1_pose.y),
            (self.t2_pose.x, self.t2_pose.y),
        )
        if started:
            self.get_logger().error(
                f'COLLISION EVENT #{self.collision_tracker.collision_count} '
                f'dist={dist:.3f} t1=({self.t1_pose.x:.2f},{self.t1_pose.y:.2f}) '
                f't2=({self.t2_pose.x:.2f},{self.t2_pose.y:.2f})'
            )

    # ---------------------- Goal control ----------------------
    def _do_go_to_goal(self) -> None:
        if self.t1_pose is None or self._current_goal is None:
            self._publish_stop()
            return
        goal = self._current_goal
        dx = goal.x - self.t1_pose.x
        dy = goal.y - self.t1_pose.y
        dist = math.hypot(dx, dy)

        if dist <= self.goal_tolerance:
            # Mark visited and advance (actual-path proximity also marks, this is safe/redundant).
            goal.visited = True
            self._last_progress_time = time.monotonic()
            self.get_logger().info(
                f'Reached goal ({goal.x:.2f},{goal.y:.2f}) coverage={self.grid.coverage_percent():.2f}%'
            )
            self._advance_goal()
            if self._current_goal is None:
                self._handle_plan_exhausted()
            else:
                self._publish_stop()
            return

        target_yaw = math.atan2(dy, dx)
        yaw_err = normalize_angle(target_yaw - self.t1_pose.theta)

        twist = Twist()
        if abs(yaw_err) > params.YAW_ALIGN_THRESHOLD:
            twist.linear.x = 0.0
            twist.angular.z = clamp(params.K_ANG * yaw_err, -self.angular_speed, self.angular_speed)
        else:
            linear = clamp(params.K_LIN * dist, 0.0, min(self.linear_speed, dist * params.SLOW_GAIN))
            # Slow down when close to goal
            if dist < params.SLOW_DISTANCE:
                linear = min(linear, max(0.2, dist * 1.0))
            # Slow down when obstacle is moderately close (but above safety)
            obs_dist = self._obstacle_distance()
            if obs_dist is not None and obs_dist < (self.safety_distance + 0.5):
                scale = clamp((obs_dist - self.collision_distance) / 1.0, 0.1, 1.0)
                linear *= scale
            twist.linear.x = linear
            twist.angular.z = clamp(params.K_ANG * yaw_err, -self.angular_speed, self.angular_speed)

        # Wall safety: don't command into walls.
        twist = self._apply_wall_safety(twist)
        self._check_stall(twist)
        self.cmd_pub.publish(twist)

    def _apply_wall_safety(self, twist: Twist) -> Twist:
        if self.t1_pose is None:
            return twist
        x, y, theta = self.t1_pose.x, self.t1_pose.y, self.t1_pose.theta
        margin = 0.15
        # Predict next position roughly
        nx = x + math.cos(theta) * twist.linear.x * (1.0 / max(self.rate_hz, 1.0))
        ny = y + math.sin(theta) * twist.linear.x * (1.0 / max(self.rate_hz, 1.0))
        if (nx < params.BOUND_MIN - margin or nx > params.BOUND_MAX + margin or
                ny < params.BOUND_MIN - margin or ny > params.BOUND_MAX + margin):
            twist.linear.x = 0.0
            # turn toward center
            center = (params.BOUND_MIN + params.BOUND_MAX) / 2.0
            desired = math.atan2(center - y, center - x)
            err = normalize_angle(desired - theta)
            twist.angular.z = clamp(params.K_ANG * err, -self.angular_speed, self.angular_speed)
        return twist

    def _check_stall(self, twist: Twist) -> None:
        # Basic stall detection: commanding linear motion but no progress.
        if abs(twist.linear.x) < 0.05:
            self._stall_started_at = None
            return
        now = time.monotonic()
        if self._stall_started_at is None:
            self._stall_started_at = now
            self._stall_ref_pose = (self.t1_pose.x, self.t1_pose.y) if self.t1_pose else None
            return
        if now - self._stall_started_at >= params.STALL_SEC:
            ref = getattr(self, '_stall_ref_pose', None)
            if ref and self.t1_pose:
                moved = math.hypot(self.t1_pose.x - ref[0], self.t1_pose.y - ref[1])
                if moved < 0.02:
                    self._record_failure('STALL', f'Stall near ({self.t1_pose.x:.2f},{self.t1_pose.y:.2f})')
                    self.get_logger().warn('STALL detected; issuing recovery turn.')
                    # Recovery: rotate in place toward center.
                    center = (params.BOUND_MIN + params.BOUND_MAX) / 2.0
                    desired = math.atan2(center - self.t1_pose.y, center - self.t1_pose.x)
                    err = normalize_angle(desired - self.t1_pose.theta)
                    t = Twist()
                    t.angular.z = clamp(params.K_ANG * err, -self.angular_speed, self.angular_speed)
                    self.cmd_pub.publish(t)
            self._stall_started_at = None

    # ---------------------- Avoidance (FR-05) ----------------------
    def _enter_avoidance(self) -> None:
        if self.state == RunState.AVOIDING:
            return
        prev = self.state
        self.state = RunState.AVOIDING
        self._avoid_started_at = time.monotonic()
        self._avoid_phase = 'rotate'
        self._avoid_phase_started_at = time.monotonic()
        self._escape_heading = self._compute_escape_heading()
        self.get_logger().warn(
            f'Entering AVOIDING (from {prev.value}) obs_dist={self._obstacle_distance_str()} goal={self._goal_str(self._current_goal)}'
        )

    def _compute_escape_heading(self) -> float:
        assert self.t1_pose is not None
        if self.t2_pose is None:
            # Fallback: turn toward center.
            center = (params.BOUND_MIN + params.BOUND_MAX) / 2.0
            return math.atan2(center - self.t1_pose.y, center - self.t1_pose.x)
        return escape_heading(
            self.t1_pose.x, self.t1_pose.y,
            self.t2_pose.x, self.t2_pose.y,
            self.t1_pose.theta,
            params.BOUND_MIN, params.BOUND_MAX,
        )

    def _do_avoidance(self) -> None:
        if self.t1_pose is None:
            self._publish_stop()
            return
        now = time.monotonic()
        if self._avoid_started_at is not None and (now - self._avoid_started_at) > self.avoidance_timeout_sec:
            self._handle_avoidance_timeout()
            return

        obs_dist = self._obstacle_distance()
        # If obstacle very close or unknown, wait.
        if obs_dist is not None and obs_dist < self.collision_distance + 0.15:
            self._enter_waiting()
            return

        # Phase 1: rotate toward escape heading.
        if self._escape_heading is None:
            self._escape_heading = self._compute_escape_heading()
        yaw_err = normalize_angle(self._escape_heading - self.t1_pose.theta)

        if self._avoid_phase == 'rotate':
            if abs(yaw_err) < 0.2:
                self._avoid_phase = 'step'
                self._avoid_phase_started_at = now
                self._publish_stop()
                return
            twist = Twist()
            twist.angular.z = clamp(params.K_ANG * yaw_err, -self.angular_speed, self.angular_speed)
            self.cmd_pub.publish(twist)
            return

        # Phase 2: short sidestep arc away from obstacle.
        if self._avoid_phase_started_at is not None and (now - self._avoid_phase_started_at) > self.avoid_step_sec:
            # Re-evaluate: if still too close, wait; else exit.
            if obs_dist is not None and obs_dist < self.safety_distance:
                self._enter_waiting()
            else:
                self._exit_avoidance_to_goal()
            return

        twist = Twist()
        # Move slowly away; keep some turning to maintain escape heading.
        twist.linear.x = 0.5
        twist.angular.z = clamp(params.K_ANG * yaw_err, -1.0, 1.0)
        twist = self._apply_wall_safety(twist)
        # Do not drive toward obstacle.
        if obs_dist is not None and obs_dist < self.safety_distance:
            # allow only if heading increases distance (rough check via projection)
            if self.t2_pose is not None:
                hx = math.cos(self.t1_pose.theta)
                hy = math.sin(self.t1_pose.theta)
                to_obs_x = self.t2_pose.x - self.t1_pose.x
                to_obs_y = self.t2_pose.y - self.t1_pose.y
                if (hx * to_obs_x + hy * to_obs_y) > 0:
                    twist.linear.x = 0.0
        self.cmd_pub.publish(twist)

    def _enter_waiting(self) -> None:
        if self.state != RunState.WAITING:
            self.get_logger().warn(
                f'Entering WAITING obs_dist={self._obstacle_distance_str()} goal={self._goal_str(self._current_goal)}'
            )
        self.state = RunState.WAITING
        if self._wait_started_at is None:
            self._wait_started_at = time.monotonic()
        self._publish_stop()

    def _do_waiting(self) -> None:
        now = time.monotonic()
        self._publish_stop()
        obs_dist = self._obstacle_distance()
        if obs_dist is not None and obs_dist >= self.clear_distance:
            self._wait_started_at = None
            self._exit_avoidance_to_goal()
            return
        if self._wait_started_at is not None and (now - self._wait_started_at) > self.wait_max_sec:
            # After waiting, try a new escape direction.
            self._wait_started_at = None
            self._avoid_phase = 'rotate'
            self._avoid_phase_started_at = now
            self._escape_heading = self._compute_escape_heading()
            self.state = RunState.AVOIDING
            self.get_logger().warn('Wait exceeded; retrying avoidance with new escape heading.')
            return
        # Also check global avoidance timeout.
        if self._avoid_started_at is not None and (now - self._avoid_started_at) > self.avoidance_timeout_sec:
            self._handle_avoidance_timeout()

    def _exit_avoidance_to_goal(self) -> None:
        self.state = RunState.REVISITING if self.planner.mode == 'revisit' else RunState.EXPLORING
        self._avoid_started_at = None
        self._wait_started_at = None
        self._avoid_phase = 'rotate'
        self._escape_heading = None
        self._publish_stop()
        self.get_logger().info(f'Obstacle clear. Resuming {self.state.value}.')

    def _handle_avoidance_timeout(self) -> None:
        goal = self._current_goal
        goal_str = self._goal_str(goal)
        self._record_failure('UNSAFE_GOAL', f'Goal blocked by obstacle beyond timeout: {goal_str}')
        self.get_logger().warn(f'UNSAFE_GOAL: {goal_str} - skipping temporarily.')
        # Skip this goal for now; revisit pass will retry.
        if self.planner.mode == 'revisit':
            self._current_goal = self.planner.skip_current_temporarily()
        else:
            self._current_goal = self.planner.advance()
        self._avoid_started_at = None
        self._wait_started_at = None
        self._avoid_phase = 'rotate'
        self._escape_heading = None
        self.state = RunState.REVISITING if self.planner.mode == 'revisit' else RunState.EXPLORING
        self._publish_stop()
        if self._current_goal is None:
            self._handle_plan_exhausted()

    # ---------------------- Goal/planning progression ----------------------
    def _advance_goal(self) -> None:
        self._current_goal = self.planner.advance()
        if self._current_goal is not None:
            self.get_logger().debug(f'Next goal: {self._goal_str(self._current_goal)}')

    def _handle_plan_exhausted(self) -> None:
        # Primary pass exhausted or revisit pass exhausted.
        missed = self.grid.missed_targets()
        if not missed:
            self.state = RunState.COMPLETED_PASS
            self.get_logger().info('All targets visited. Exploration complete.')
            self._publish_stop()
            self._print_summary()
            return

        if self.planner.mode == 'primary':
            # Start first revisit pass.
            self._start_revisit_pass()
            return

        # Revisit pass exhausted.
        if self._revisit_pass_count < self.revisit_max_passes:
            self._start_revisit_pass()
        else:
            # Unresolved targets remain.
            for pt in missed:
                self._record_failure('UNREACHABLE_OR_UNSAFE', f'Unvisited target: ({pt.x:.2f},{pt.y:.2f})')
            self.state = RunState.COMPLETED_WITH_FAILURES
            self.get_logger().error(
                f'Exploration finished with {len(missed)} missed targets after {self._revisit_pass_count} revisit passes.'
            )
            self._publish_stop()
            self._print_summary()

    def _start_revisit_pass(self) -> None:
        self._revisit_pass_count += 1
        if self.t1_pose is None:
            return
        missed_count = self.planner.start_revisit(self.t1_pose.x, self.t1_pose.y)
        if missed_count == 0:
            self.state = RunState.COMPLETED_PASS
            self.get_logger().info('No missed targets. Exploration complete.')
            self._print_summary()
            return
        self.state = RunState.REVISITING
        self._current_goal = self.planner.current_goal()
        self._avoid_started_at = None
        self._wait_started_at = None
        self.get_logger().warn(
            f'Starting revisit pass {self._revisit_pass_count}/{self.revisit_max_passes} '
            f'for {missed_count} missed targets. First goal: {self._goal_str(self._current_goal)}'
        )

    # ---------------------- Metrics / summary (FR-07) ----------------------
    def _log_metrics(self) -> None:
        visited, total, pct = self.grid.snapshot()
        missed = total - visited
        self.get_logger().info(
            f'[METRICS] coverage={pct:.2f}% ({visited}/{total}) '
            f'dist_t1={self.distance_t1:.2f} dist_t2={self.distance_t2:.2f} '
            f'collisions={self.collision_tracker.collision_count} missed={missed} '
            f'state={self.state.value} revisit_pass={self._revisit_pass_count}'
        )

    def _print_summary(self) -> None:
        if self._summary_printed:
            return
        self._summary_printed = True
        visited, total, pct = self.grid.snapshot()
        missed = [f'({p.x:.2f},{p.y:.2f})' for p in self.grid.missed_targets()]
        # Determine PASS/FAIL
        unresolved = [f for f in self.failure_states if f.startswith('UNREACHABLE_OR_UNSAFE') or f.startswith('SPAWN_FAILED') or f.startswith('POSE_TIMEOUT')]
        is_pass = (len(missed) == 0 and self.collision_tracker.collision_count == 0 and len(unresolved) == 0 and pct >= 100.0)
        result = 'PASS' if is_pass else 'FAIL'
        lines = [
            '=== COVERAGE SUMMARY ===',
            f'coverage_percent: {pct:.2f}',
            f'visited: {visited}/{total}',
            f'distance_turtle1: {self.distance_t1:.2f}',
            f'distance_turtle2: {self.distance_t2:.2f}',
            f'collision_count: {self.collision_tracker.collision_count}',
            f'missed_targets_count: {len(missed)}',
            f'missed_targets: {missed if missed else "[]"}',
            f'failure_states: {self.failure_states if self.failure_states else "[]"}',
            f'revisit_passes: {self._revisit_pass_count}',
            f'result: {result}',
            '========================',
        ]
        summary = '\n'.join(lines)
        # Print to logger and stdout (FR-07 requires output; logger is primary in ROS).
        self.get_logger().info('\n' + summary)
        print(summary, flush=True)

    # ---------------------- Helpers ----------------------
    def _publish_stop(self) -> None:
        self.cmd_pub.publish(Twist())

    def _goal_str(self, goal: Optional[GridPoint]) -> str:
        if goal is None:
            return 'None'
        return f'({goal.x:.2f},{goal.y:.2f})'

    def _obstacle_distance_str(self) -> str:
        d = self._obstacle_distance()
        return f'{d:.3f}' if d is not None else 'N/A'

    def _record_failure(self, code: str, detail: str) -> None:
        entry = f'{code}: {detail}'
        # Avoid flooding identical failures
        key = f'{code}:{detail}'
        if key in self._failure_set:
            return
        # For SENSOR_UNCERTAIN/STALL allow code-level dedupe to avoid log spam
        if code in ('SENSOR_UNCERTAIN',) and any(f.startswith(code) for f in self.failure_states):
            return
        self._failure_set.add(key)
        self.failure_states.append(entry)
        self.get_logger().warn(f'Failure recorded: {entry}')

    def _fail(self, reason: str) -> None:
        self.state = RunState.FAILED
        self._publish_stop()
        self.get_logger().error(f'FAILED: {reason}')
        self._print_summary()


def main(args=None) -> None:
    rclpy.init(args=args)
    node = CoverageController()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().warn('Interrupted by user. Printing summary.')
    finally:
        try:
            node._publish_stop()
            node._print_summary()
        except Exception:
            pass
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
