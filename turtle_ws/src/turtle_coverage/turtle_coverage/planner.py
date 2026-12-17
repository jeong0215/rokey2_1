"""Coverage planners: boustrophedon primary path and nearest-unvisited revisit."""

from __future__ import annotations

from math import hypot
from typing import List, Optional

from .grid import GridMap, GridPoint


def boustrophedon_path(grid: GridMap) -> List[GridPoint]:
    """Return lawnmower-ordered targets covering the full grid once."""
    # Group by row index j (y). GridMap stores all points; reconstruct row order.
    rows = {}
    for p in grid.targets:
        rows.setdefault(p.j, []).append(p)
    ordered: List[GridPoint] = []
    for j in sorted(rows.keys()):
        row = sorted(rows[j], key=lambda p: p.i)
        if j % 2 == 0:
            ordered.extend(row)
        else:
            ordered.extend(reversed(row))
    return ordered


class CoveragePlanner:
    """Plans primary coverage and revisit targets."""

    def __init__(self, grid: GridMap) -> None:
        self.grid = grid
        self.primary_path: List[GridPoint] = boustrophedon_path(grid)
        self._primary_index = 0
        self._revisit_list: List[GridPoint] = []
        self._revisit_index = 0
        self.mode = 'primary'  # primary | revisit | done

    def reset_primary(self) -> None:
        self._primary_index = 0
        self.mode = 'primary'

    def start_revisit(self, x: float, y: float) -> int:
        """Build nearest-unvisited revisit list. Returns number of missed targets."""
        missed = self.grid.missed_targets()
        self._revisit_list = _order_nearest(missed, x, y)
        self._revisit_index = 0
        self.mode = 'revisit' if self._revisit_list else 'done'
        return len(self._revisit_list)

    def current_goal(self) -> Optional[GridPoint]:
        if self.mode == 'primary':
            self._advance_primary_past_visited()
            if self._primary_index < len(self.primary_path):
                return self.primary_path[self._primary_index]
            return None
        if self.mode == 'revisit':
            self._advance_revisit_past_visited()
            if self._revisit_index < len(self._revisit_list):
                return self._revisit_list[self._revisit_index]
            return None
        return None

    def advance(self) -> Optional[GridPoint]:
        """Mark current goal slot as consumed and return next goal."""
        if self.mode == 'primary':
            self._primary_index += 1
            self._advance_primary_past_visited()
            if self._primary_index >= len(self.primary_path):
                return None
            return self.primary_path[self._primary_index]
        if self.mode == 'revisit':
            self._revisit_index += 1
            self._advance_revisit_past_visited()
            if self._revisit_index >= len(self._revisit_list):
                return None
            return self._revisit_list[self._revisit_index]
        return None

    def skip_current_temporarily(self) -> Optional[GridPoint]:
        """Move current goal to end of revisit queue (used for blocked targets)."""
        if self.mode == 'revisit':
            if self._revisit_index < len(self._revisit_list):
                goal = self._revisit_list.pop(self._revisit_index)
                self._revisit_list.append(goal)
                self._advance_revisit_past_visited()
                if self._revisit_index < len(self._revisit_list):
                    return self._revisit_list[self._revisit_index]
                return None
        # In primary mode, skip ahead (it will be caught by revisit pass).
        if self.mode == 'primary':
            self._primary_index += 1
            self._advance_primary_past_visited()
            if self._primary_index < len(self.primary_path):
                return self.primary_path[self._primary_index]
        return None

    def primary_done(self) -> bool:
        self._advance_primary_past_visited()
        return self._primary_index >= len(self.primary_path)

    def revisit_done(self) -> bool:
        self._advance_revisit_past_visited()
        return self._revisit_index >= len(self._revisit_list)

    def _advance_primary_past_visited(self) -> None:
        while self._primary_index < len(self.primary_path):
            if self.primary_path[self._primary_index].visited:
                self._primary_index += 1
            else:
                break

    def _advance_revisit_past_visited(self) -> None:
        while self._revisit_index < len(self._revisit_list):
            if self._revisit_list[self._revisit_index].visited:
                self._revisit_index += 1
            else:
                break


def _order_nearest(points: List[GridPoint], x: float, y: float) -> List[GridPoint]:
    remaining = list(points)
    ordered: List[GridPoint] = []
    cx, cy = x, y
    while remaining:
        idx = min(range(len(remaining)), key=lambda k: hypot(remaining[k].x - cx, remaining[k].y - cy))
        pt = remaining.pop(idx)
        ordered.append(pt)
        cx, cy = pt.x, pt.y
    return ordered
