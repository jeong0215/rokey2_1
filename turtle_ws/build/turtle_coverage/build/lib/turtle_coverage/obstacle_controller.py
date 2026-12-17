"""Dynamic obstacle controller for turtle2 (FR-04)."""

from __future__ import annotations

import math
from enum import Enum
from typing import Optional

import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node
from turtlesim.msg import Pose

from . import params
from .safety import normalize_angle


class PatrolState(Enum):
    FORWARD = 'FORWARD'
    TURNING = 'TURNING'


class ObstacleController(Node):
    """Moves turtle2 as a dynamic obstacle using a simple patrol pattern."""

    def __init__(self) -> None:
        super().__init__('obstacle_controller')

        # Parameters
        self.declare_parameter('pattern', params.OBSTACLE_PATTERN)
        self.declare_parameter('linear_speed', params.OBSTACLE_LINEAR_SPEED)
        self.declare_parameter('angular_speed', params.OBSTACLE_ANGULAR_SPEED)
        self.declare_parameter('min_x', params.OBSTACLE_MIN_X)
        self.declare_parameter('max_x', params.OBSTACLE_MAX_X)
        self.declare_parameter('min_y', params.OBSTACLE_MIN_Y)
        self.declare_parameter('max_y', params.OBSTACLE_MAX_Y)
        self.declare_parameter('control_rate_hz', params.CONTROL_RATE_HZ)

        self.pattern = str(self.get_parameter('pattern').value).lower()
        self.linear_speed = float(self.get_parameter('linear_speed').value)
        self.angular_speed = float(self.get_parameter('angular_speed').value)
        self.min_x = float(self.get_parameter('min_x').value)
        self.max_x = float(self.get_parameter('max_x').value)
        self.min_y = float(self.get_parameter('min_y').value)
        self.max_y = float(self.get_parameter('max_y').value)
        self.rate_hz = float(self.get_parameter('control_rate_hz').value)

        self.pose: Optional[Pose] = None
        self.state = PatrolState.FORWARD
        self._turn_target: Optional[float] = None
        self._figure8_phase = 0.0

        self.create_subscription(Pose, '/turtle2/pose', self._on_pose, 10)
        self.cmd_pub = self.create_publisher(Twist, '/turtle2/cmd_vel', 10)
        self.timer = self.create_timer(1.0 / max(self.rate_hz, 1.0), self._on_timer)

        self.get_logger().info(
            f'Obstacle controller started (pattern={self.pattern}, v={self.linear_speed}, w={self.angular_speed})'
        )

    def _on_pose(self, msg: Pose) -> None:
        self.pose = msg

    def _on_timer(self) -> None:
        if self.pose is None:
            return
        if self.pattern == 'circle':
            self._run_circle()
        elif self.pattern == 'figure8':
            self._run_figure8()
        else:
            self._run_line_patrol()

    def _publish(self, linear: float, angular: float) -> None:
        msg = Twist()
        msg.linear.x = float(linear)
        msg.angular.z = float(angular)
        self.cmd_pub.publish(msg)

    def _run_line_patrol(self) -> None:
        assert self.pose is not None
        x = self.pose.x
        theta = self.pose.theta

        if self.state == PatrolState.FORWARD:
            # Turn around near horizontal bounds.
            near_left = x <= self.min_x and math.cos(theta) < 0.0
            near_right = x >= self.max_x and math.cos(theta) > 0.0
            # Also handle case where heading is odd: just use position bands.
            near_left = near_left or (x <= self.min_x)
            near_right = near_right or (x >= self.max_x)
            if near_left or near_right:
                # Target heading: face opposite direction.
                if near_right:
                    self._turn_target = math.pi
                else:
                    self._turn_target = 0.0
                self.state = PatrolState.TURNING
                self._publish(0.0, self._turn_direction(theta, self._turn_target) * self.angular_speed)
                return
            self._publish(self.linear_speed, 0.0)
            return

        # TURNING
        target = self._turn_target if self._turn_target is not None else 0.0
        err = normalize_angle(target - theta)
        if abs(err) < params.OBSTACLE_TURN_TOL:
            self.state = PatrolState.FORWARD
            self._turn_target = None
            self._publish(self.linear_speed, 0.0)
            return
        direction = 1.0 if err >= 0.0 else -1.0
        # slow down near completion to avoid overshoot
        ang = direction * min(self.angular_speed, max(0.4, abs(err) * 2.0))
        self._publish(0.0, ang)

    def _turn_direction(self, current: float, target: float) -> float:
        err = normalize_angle(target - current)
        return 1.0 if err >= 0.0 else -1.0

    def _run_circle(self) -> None:
        # Simple constant-velocity circle. If near wall, steer inward.
        assert self.pose is not None
        x, y, theta = self.pose.x, self.pose.y, self.pose.theta
        ang = self.angular_speed
        if x < self.min_x + 0.5 or x > self.max_x - 0.5 or y < self.min_y + 0.5 or y > self.max_y - 0.5:
            # steer toward center
            center = (self.min_x + self.max_x) / 2.0
            desired = math.atan2(center - y, center - x)
            err = normalize_angle(desired - theta)
            ang = max(-self.angular_speed, min(self.angular_speed, 2.0 * err))
        self._publish(self.linear_speed * 0.8, ang)

    def _run_figure8(self) -> None:
        # Alternate angular sign periodically.
        assert self.pose is not None
        self._figure8_phase += 1.0 / max(self.rate_hz, 1.0)
        period = 8.0
        sign = 1.0 if (int(self._figure8_phase / period) % 2 == 0) else -1.0
        ang = sign * self.angular_speed * 0.7
        # wall safety
        x, y, theta = self.pose.x, self.pose.y, self.pose.theta
        if x < self.min_x + 0.5 or x > self.max_x - 0.5 or y < self.min_y + 0.5 or y > self.max_y - 0.5:
            center = (self.min_x + self.max_x) / 2.0
            desired = math.atan2(center - y, center - x)
            err = normalize_angle(desired - theta)
            ang = max(-self.angular_speed, min(self.angular_speed, 2.0 * err))
        self._publish(self.linear_speed * 0.8, ang)


def main(args=None) -> None:
    rclpy.init(args=args)
    node = ObstacleController()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        try:
            node._publish(0.0, 0.0)
        except Exception:
            pass
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
