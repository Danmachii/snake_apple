from __future__ import annotations

from config import DIR_RIGHT, GRID_COLS, GRID_ROWS

GridPos = tuple[int, int]
Direction = tuple[int, int]


class Snake:
    """Manages snake segments, buffered directional input, movement, and collisions."""

    def __init__(self) -> None:
        self.segments: list[GridPos] = []
        self.direction: Direction = DIR_RIGHT
        self.next_dir: Direction = DIR_RIGHT
        self.is_moving: bool = False
        self._pending_growth: int = 0
        self.reset()

    def reset(self) -> None:
        center_row = GRID_ROWS // 2
        start_col = 4
        self.segments = [
            (start_col, center_row),
            (start_col - 1, center_row),
            (start_col - 2, center_row),
        ]
        self.direction = DIR_RIGHT
        self.next_dir = DIR_RIGHT
        self.is_moving = False
        self._pending_growth = 0

    @property
    def head(self) -> GridPos:
        return self.segments[0]

    def set_direction(self, requested_dir: Direction) -> bool:
        """Buffer the next direction while blocking 180-degree reversals."""
        if requested_dir == self.next_dir and self.is_moving:
            return False

        # Compare against the last committed movement direction to prevent
        # rapid double-key presses from reversing directly into the neck.
        if (
            requested_dir[0] == -self.direction[0]
            and requested_dir[1] == -self.direction[1]
        ):
            return False

        was_moving = self.is_moving
        self.next_dir = requested_dir
        self.is_moving = True
        return requested_dir != self.direction or not was_moving

    def grow(self, amount: int = 1) -> None:
        self._pending_growth += amount

    def step(self) -> GridPos:
        """Advance the snake by one grid cell and return the new head position."""
        if not self.is_moving:
            return self.head

        self.direction = self.next_dir
        new_head = (
            self.head[0] + self.direction[0],
            self.head[1] + self.direction[1],
        )
        self.segments.insert(0, new_head)

        if self._pending_growth > 0:
            self._pending_growth -= 1
        else:
            self.segments.pop()

        return new_head

    def has_wall_collision(self) -> bool:
        col, row = self.head
        return col < 0 or col >= GRID_COLS or row < 0 or row >= GRID_ROWS

    def has_self_collision(self) -> bool:
        return self.head in self.segments[1:]

    def has_collision(self) -> bool:
        return self.has_wall_collision() or self.has_self_collision()
