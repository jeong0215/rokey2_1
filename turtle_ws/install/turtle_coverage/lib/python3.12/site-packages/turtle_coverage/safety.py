"""Safety, distance, and collision helpers."""

from __future__ import annotations

from math import atan2, cos, hypot, pi, sin
from typing import Optional, Tuple


def normalize_angle(angle: float) -> float:
    """Normalize angle to [-pi, pi]."""
    a = (angle + pi) % (2.0 * pi) - pi
    # Handle edge case where modulo yields -pi
    if a <= -pi:
        a += 2.0 * pi
    return a


def distance(a_x: float, a_y: float, b_x: float, b_y: float) -> float:
    return hypot(a_x - b_x, a_y - b_y)


def relative_bearing(from_x: float, from_y: float, from_theta: float, to_x: float, to_y: float) -> float:
    """Bearing of target point relative to current heading, normalized to [-pi, pi]."""
    return normalize_angle(atan2(to_y - from_y, to_x - from_x) - from_theta)


def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(high, value))


def point_in_bounds(x: float, y: float, min_xy: float, max_xy: float) -> bool:
    return min_xy <= x <= max_xy and min_xy <= y <= max_xy


def escape_heading(
    self_x: float,
    self_y: float,
    obstacle_x: float,
    obstacle_y: float,
    current_theta: float,
    bound_min: float,
    bound_max: float,
) -> float:
    """Choose a heading that moves away from obstacle while staying in bounds.

    Picks the side (left/right of obstacle direction) that has more room.
    """
    angle_to_obs = atan2(obstacle_y - self_y, obstacle_x - self_x)
    # Two candidate escape directions: perpendicular away.
    candidates = [normalize_angle(angle_to_obs + pi / 2.0), normalize_angle(angle_to_obs - pi / 2.0)]

    def score(heading: float) -> float:
        # Project a short step and score by distance from walls and from obstacle.
        step = 0.8
        nx = self_x + cos(heading) * step
        ny = self_y + sin(heading) * step
        # Penalize out of bounds heavily.
        wall_penalty = 0.0
        if nx < bound_min or nx > bound_max or ny < bound_min or ny > bound_max:
            wall_penalty -= 100.0
        margin = min(nx - bound_min, bound_max - nx, ny - bound_min, bound_max - ny)
        # Prefer heading that also increases distance from obstacle.
        obs_dist = hypot(nx - obstacle_x, ny - obstacle_y)
        # Small preference for less turning.
        turn_cost = abs(normalize_angle(heading - current_theta)) * 0.1
        return wall_penalty + margin + obs_dist - turn_cost

    scored = [(score(h), h) for h in candidates]
    scored.sort(reverse=True)
    # If both are bad (out of bounds), pick the one pointing more toward center.
    if scored[0][0] < -50:
        center_angle = atan2((bound_min + bound_max) / 2.0 - self_y,
                             (bound_min + bound_max) / 2.0 - self_x)
        # Choose candidate closer to center direction.
        return min(candidates, key=lambda h: abs(normalize_angle(h - center_angle)))
    return scored[0][1]


class CollisionTracker:
    """Counts collision events with hysteresis (not per-tick)."""

    def __init__(self, collision_distance: float, release_margin: float = 0.1) -> None:
        self.collision_distance = collision_distance
        self.release_distance = collision_distance + release_margin
        self.collision_count = 0
        self._in_collision = False
        self.events = []  # list of dicts

    def update(self, dist: float, t_sec: float, t1_pose: Tuple[float, float], t2_pose: Tuple[float, float]) -> bool:
        """Update state. Returns True when a new collision event starts."""
        started = False
        if not self._in_collision and dist < self.collision_distance:
            self._in_collision = True
            self.collision_count += 1
            started = True
            self.events.append({
                'time_sec': round(t_sec, 3),
                'distance': round(dist, 4),
                'turtle1': (round(t1_pose[0], 3), round(t1_pose[1], 3)),
                'turtle2': (round(t2_pose[0], 3), round(t2_pose[1], 3)),
            })
        elif self._in_collision and dist >= self.release_distance:
            self._in_collision = False
        return started

    @property
    def in_collision(self) -> bool:
        return self._in_collision
