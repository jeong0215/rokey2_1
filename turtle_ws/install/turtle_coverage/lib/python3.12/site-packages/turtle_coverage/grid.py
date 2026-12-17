"""Grid generation, visited tracking, and coverage calculation."""

from __future__ import annotations

from dataclasses import dataclass
from math import hypot
from typing import List, Tuple

from . import params


@dataclass
class GridPoint:
    i: int
    j: int
    x: float
    y: float
    visited: bool = False


class GridMap:
    """Represents the 0.5-step target grid and visited state."""

    def __init__(
        self,
        grid_min: float = params.GRID_MIN,
        grid_max: float = params.GRID_MAX,
        grid_step: float = params.GRID_STEP,
        visit_radius: float = params.VISIT_RADIUS,
    ) -> None:
        self.grid_min = float(grid_min)
        self.grid_max = float(grid_max)
        self.grid_step = float(grid_step)
        self.visit_radius = float(visit_radius)
        self.targets: List[GridPoint] = []
        self._index = {}
        self._build()

    def _build(self) -> None:
        self.targets.clear()
        self._index.clear()
        # Inclusive range for 0.5..10.5 step 0.5 => 21 points.
        count = int(round((self.grid_max - self.grid_min) / self.grid_step)) + 1
        for j in range(count):
            y = self.grid_min + j * self.grid_step
            for i in range(count):
                x = self.grid_min + i * self.grid_step
                pt = GridPoint(i=i, j=j, x=round(x, 6), y=round(y, 6), visited=False)
                self._index[(i, j)] = pt
                self.targets.append(pt)

    @property
    def total_targets(self) -> int:
        return len(self.targets)

    @property
    def visited_count(self) -> int:
        return sum(1 for p in self.targets if p.visited)

    def coverage_percent(self) -> float:
        if not self.targets:
            return 0.0
        return (self.visited_count / self.total_targets) * 100.0

    def missed_targets(self) -> List[GridPoint]:
        return [p for p in self.targets if not p.visited]

    def mark_visited_by_pose(self, x: float, y: float) -> int:
        """Mark all targets within visit_radius of pose as visited.

        Returns the number of newly visited targets.
        This implements actual-path based visit detection (no teleport).
        """
        newly = 0
        r = self.visit_radius
        for p in self.targets:
            if p.visited:
                continue
            if hypot(p.x - x, p.y - y) <= r:
                p.visited = True
                newly += 1
        return newly

    def is_visited(self, i: int, j: int) -> bool:
        pt = self._index.get((i, j))
        return bool(pt and pt.visited)

    def nearest_unvisited(self, x: float, y: float) -> GridPoint | None:
        candidates = self.missed_targets()
        if not candidates:
            return None
        return min(candidates, key=lambda p: hypot(p.x - x, p.y - y))

    def snapshot(self) -> Tuple[int, int, float]:
        visited = self.visited_count
        total = self.total_targets
        pct = (visited / total * 100.0) if total else 0.0
        return visited, total, pct
