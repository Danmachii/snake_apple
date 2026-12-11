from __future__ import annotations

import json
import pygame

from config import (
    DIR_DOWN,
    DIR_LEFT,
    DIR_RIGHT,
    DIR_UP,
    FPS,
    HIGH_SCORE_FILE,
    MOVE_INTERVAL_MS,
    WINDOW_HEIGHT,
    WINDOW_TITLE,
    WINDOW_WIDTH,
)
from entities.apple import Apple
from entities.snake import Direction, Snake
from renderer import Renderer
from sound import SoundManager

KEY_TO_DIRECTION: dict[int, Direction] = {
    pygame.K_UP: DIR_UP,
    pygame.K_w: DIR_UP,
    pygame.K_DOWN: DIR_DOWN,
    pygame.K_s: DIR_DOWN,
    pygame.K_LEFT: DIR_LEFT,
    pygame.K_a: DIR_LEFT,
    pygame.K_RIGHT: DIR_RIGHT,
    pygame.K_d: DIR_RIGHT,
}


class Game:
    """Orchestrates the game loop, input handling, scoring, and state transitions."""

    def __init__(self) -> None:
        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption(WINDOW_TITLE)
        self.clock = pygame.time.Clock()

        self.sound = SoundManager()
        self.renderer = Renderer(self.screen)
        self.snake = Snake()
        self.apple = Apple()

        self.score: int = 0
        self.high_score: int = self._load_high_score()
        self.is_running: bool = True
        self.is_game_over: bool = False
        self.has_won: bool = False
        self._move_timer_ms: int = 0

        self.reset()

    def _load_high_score(self) -> int:
        if not HIGH_SCORE_FILE.exists():
            return 0
        try:
            data = json.loads(HIGH_SCORE_FILE.read_text(encoding="utf-8"))
            value = data.get("high_score", 0)
            return value if isinstance(value, int) and value >= 0 else 0
        except (OSError, ValueError, TypeError):
            return 0

    def _save_high_score(self) -> None:
        try:
            payload = {"high_score": self.high_score}
            HIGH_SCORE_FILE.write_text(
                json.dumps(payload, indent=2) + "\n",
                encoding="utf-8",
            )
        except OSError:
            pass

    def reset(self) -> None:
        self.snake.reset()
        self.apple.reset_default(self.snake.segments)
        self.score = 0
        self.is_game_over = False
        self.has_won = False
        self._move_timer_ms = 0

    def run(self) -> None:
        while self.is_running:
            dt_ms = self.clock.tick(FPS)
            self._handle_events()
            self._update(dt_ms)
            self._render()

        pygame.quit()

    def _handle_events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.is_running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if self.renderer.mute_button_rect.collidepoint(event.pos):
                    self.sound.toggle_mute()
            elif event.type == pygame.KEYDOWN:
                self._handle_keydown(event.key)

    def _handle_keydown(self, key: int) -> None:
        if key == pygame.K_ESCAPE:
            self.is_running = False
            return

        if key == pygame.K_m:
            self.sound.toggle_mute()
            return

        if self.is_game_over:
            if key in (pygame.K_SPACE, pygame.K_RETURN):
                self.reset()
            return

        requested_dir = KEY_TO_DIRECTION.get(key)
        if requested_dir is not None:
            if self.snake.set_direction(requested_dir):
                self.sound.play_turn()

    def _update(self, dt_ms: int) -> None:
        if self.is_game_over or not self.snake.is_moving:
            return

        self._move_timer_ms += dt_ms
        if self._move_timer_ms < MOVE_INTERVAL_MS:
            return

        self._move_timer_ms -= MOVE_INTERVAL_MS
        self.snake.step()

        if self.snake.has_collision():
            self.is_game_over = True
            self.sound.play_game_over()
            return

        if self.snake.head == self.apple.position:
            self.snake.grow()
            self.score += 1
            if self.score > self.high_score:
                self.high_score = self.score
                self._save_high_score()

            self.sound.play_eat()
            has_space = self.apple.spawn(self.snake.segments)
            if not has_space:
                self.has_won = True
                self.is_game_over = True

    def _render(self) -> None:
        self.renderer.render(
            snake=self.snake,
            apple=self.apple,
            score=self.score,
            high_score=self.high_score,
            is_muted=self.sound.is_muted,
            is_game_over=self.is_game_over,
            has_won=self.has_won,
        )
        pygame.display.flip()
