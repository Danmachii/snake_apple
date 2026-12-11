from __future__ import annotations

import random
from typing import Iterable

from config import GRID_COLS, GRID_ROWS

GridPos = tuple[int, int]


class Apple:
    """Represents the collectible apple and spawns it on unoccupied grid cells."""

    def __init__(self) -> None:
        self.position: GridPos = (GRID_COLS - 5, GRID_ROWS // 2)

    def reset_default(self, occupied: Iterable[GridPos]) -> bool:
        default_pos = (GRID_COLS - 5, GRID_ROWS // 2)
        occupied_set = set(occupied)
        if default_pos not in occupied_set:
            self.position = default_pos
            return True
        return self.spawn(occupied_set)

    def spawn(self, occupied: Iterable[GridPos]) -> bool:
        """Place the apple on a random empty cell. Returns False if the board is full."""
        occupied_set = set(occupied)
        available = [
            (col, row)
            for col in range(GRID_COLS)
            for row in range(GRID_ROWS)
            if (col, row) not in occupied_set
        ]
        if not available:
            return False

        self.position = random.choice(available)
        return True
