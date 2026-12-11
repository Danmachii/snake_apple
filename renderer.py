from __future__ import annotations

import math
import pygame

from config import (
    APPLE_HIGHLIGHT,
    APPLE_LEAF,
    APPLE_RED,
    APPLE_STEM,
    BOARD_HEIGHT,
    BOARD_WIDTH,
    BORDER_SIZE,
    CARD_BG,
    CARD_BORDER,
    CELL_SIZE,
    EYE_PUPIL,
    EYE_WHITE,
    FRAME_BG,
    GRID_COLS,
    GRID_DARK,
    GRID_LIGHT,
    GRID_ROWS,
    HEADER_BG,
    HEADER_HEIGHT,
    OVERLAY_RGBA,
    SHADOW_RGBA,
    SNAKE_BLUE,
    SNAKE_BLUE_DARK,
    TEXT_MUTED,
    TEXT_WHITE,
    TROPHY_GOLD,
    TROPHY_SHADE,
    WINDOW_HEIGHT,
    WINDOW_WIDTH,
)
from entities.apple import Apple
from entities.snake import GridPos, Snake


class Renderer:
    """Handles all drawing for the header, arena, shadows, snake, apple, and overlays."""

    def __init__(self, surface: pygame.Surface) -> None:
        self.surface = surface
        self.board_origin = (BORDER_SIZE, HEADER_HEIGHT + BORDER_SIZE)
        self.mute_button_rect = pygame.Rect(
            WINDOW_WIDTH - 56,
            (HEADER_HEIGHT - 40) // 2,
            40,
            40,
        )

        self._font_score = pygame.font.SysFont("segoeui", 24, bold=True)
        self._font_title = pygame.font.SysFont("segoeui", 36, bold=True)
        self._font_body = pygame.font.SysFont("segoeui", 20, bold=True)
        self._font_hint = pygame.font.SysFont("segoeui", 16)

        # Reusable alpha layer so overlapping shadow primitives stay uniform.
        self._shadow_layer = pygame.Surface(
            (WINDOW_WIDTH, WINDOW_HEIGHT),
            pygame.SRCALPHA,
        )
        self._board_cache = self._build_board_surface()

    def _build_board_surface(self) -> pygame.Surface:
        board_surface = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT - HEADER_HEIGHT))
        board_surface.fill(FRAME_BG)

        for row in range(GRID_ROWS):
            for col in range(GRID_COLS):
                tile_color = GRID_LIGHT if (col + row) % 2 == 0 else GRID_DARK
                tile_rect = pygame.Rect(
                    BORDER_SIZE + col * CELL_SIZE,
                    BORDER_SIZE + row * CELL_SIZE,
                    CELL_SIZE,
                    CELL_SIZE,
                )
                pygame.draw.rect(board_surface, tile_color, tile_rect)

        return board_surface

    def render(
        self,
        snake: Snake,
        apple: Apple,
        score: int,
        high_score: int,
        is_muted: bool,
        is_game_over: bool,
        has_won: bool = False,
    ) -> None:
        self._draw_header(score, high_score, is_muted)
        self.surface.blit(self._board_cache, (0, HEADER_HEIGHT))

        self._shadow_layer.fill((0, 0, 0, 0))
        self._draw_apple_shadow(apple.position)
        self._draw_snake_shadow(snake)
        self.surface.blit(self._shadow_layer, (0, 0))

        self._draw_apple(apple.position)
        self._draw_snake(snake)

        if is_game_over:
            self._draw_game_over_overlay(score, high_score, has_won)

    def _grid_to_center(self, pos: GridPos) -> tuple[int, int]:
        origin_x, origin_y = self.board_origin
        return (
            origin_x + pos[0] * CELL_SIZE + CELL_SIZE // 2,
            origin_y + pos[1] * CELL_SIZE + CELL_SIZE // 2,
        )

    def _draw_header(self, score: int, high_score: int, is_muted: bool) -> None:
        pygame.draw.rect(
            self.surface,
            HEADER_BG,
            pygame.Rect(0, 0, WINDOW_WIDTH, HEADER_HEIGHT),
        )

        center_y = HEADER_HEIGHT // 2

        # Current score with apple icon
        self._draw_apple_icon(self.surface, (34, center_y + 2), radius=12)
        score_text = self._font_score.render(str(score), True, TEXT_WHITE)
        self.surface.blit(
            score_text,
            (56, center_y - score_text.get_height() // 2),
        )

        # High score with gold trophy icon
        trophy_x = 132
        self._draw_trophy_icon(self.surface, (trophy_x, center_y))
        high_text = self._font_score.render(str(high_score), True, TEXT_WHITE)
        self.surface.blit(
            high_text,
            (trophy_x + 22, center_y - high_text.get_height() // 2),
        )

        # Speaker mute toggle on the right
        self._draw_speaker_icon(self.surface, self.mute_button_rect, is_muted)

    def _draw_apple_icon(
        self,
        target: pygame.Surface,
        center: tuple[int, int],
        radius: int,
    ) -> None:
        cx, cy = center
        pygame.draw.circle(target, APPLE_RED, (cx, cy), radius)

        highlight_r = max(2, radius // 4)
        pygame.draw.circle(
            target,
            APPLE_HIGHLIGHT,
            (cx - radius // 3, cy - radius // 3),
            highlight_r,
        )

        # Stem
        stem_top = (cx + 1, cy - radius - max(3, radius // 3))
        stem_bottom = (cx - 1, cy - radius + 2)
        pygame.draw.line(target, APPLE_STEM, stem_bottom, stem_top, max(2, radius // 5))

        # Leaf
        leaf_rect = pygame.Rect(
            cx + 1,
            cy - radius - max(3, radius // 3),
            max(7, int(radius * 0.75)),
            max(4, int(radius * 0.45)),
        )
        pygame.draw.ellipse(target, APPLE_LEAF, leaf_rect)

    def _draw_trophy_icon(
        self,
        target: pygame.Surface,
        center: tuple[int, int],
    ) -> None:
        cx, cy = center

        # Handles
        left_handle = pygame.Rect(cx - 14, cy - 10, 7, 10)
        right_handle = pygame.Rect(cx + 7, cy - 10, 7, 10)
        pygame.draw.arc(target, TROPHY_GOLD, left_handle, math.pi * 0.5, math.pi * 1.5, 2)
        pygame.draw.arc(target, TROPHY_GOLD, right_handle, -math.pi * 0.5, math.pi * 0.5, 2)

        # Cup body
        cup_rect = pygame.Rect(cx - 9, cy - 12, 18, 13)
        pygame.draw.rect(
            target,
            TROPHY_GOLD,
            cup_rect,
            border_top_left_radius=2,
            border_top_right_radius=2,
            border_bottom_left_radius=8,
            border_bottom_right_radius=8,
        )
        pygame.draw.rect(target, TROPHY_SHADE, pygame.Rect(cx + 2, cy - 11, 5, 10), border_radius=2)

        # Stem and pedestal
        pygame.draw.rect(target, TROPHY_GOLD, pygame.Rect(cx - 2, cy + 1, 4, 6))
        pygame.draw.rect(target, TROPHY_SHADE, pygame.Rect(cx - 7, cy + 7, 14, 4), border_radius=2)

    def _draw_speaker_icon(
        self,
        target: pygame.Surface,
        rect: pygame.Rect,
        is_muted: bool,
    ) -> None:
        cx, cy = rect.center
        icon_color = TEXT_MUTED if is_muted else TEXT_WHITE

        # Speaker body + cone
        body_rect = pygame.Rect(cx - 12, cy - 5, 6, 10)
        pygame.draw.rect(target, icon_color, body_rect, border_radius=1)

        cone_points = [
            (cx - 7, cy - 5),
            (cx, cy - 10),
            (cx, cy + 10),
            (cx - 7, cy + 5),
        ]
        pygame.draw.polygon(target, icon_color, cone_points)

        if is_muted:
            # Diagonal mute cross
            pygame.draw.line(target, TEXT_WHITE, (cx + 4, cy - 5), (cx + 12, cy + 5), 2)
            pygame.draw.line(target, TEXT_WHITE, (cx + 12, cy - 5), (cx + 4, cy + 5), 2)
        else:
            # Sound wave arcs
            inner_arc = pygame.Rect(cx - 1, cy - 6, 9, 12)
            outer_arc = pygame.Rect(cx + 1, cy - 10, 13, 20)
            pygame.draw.arc(target, icon_color, inner_arc, -math.pi * 0.35, math.pi * 0.35, 2)
            pygame.draw.arc(target, icon_color, outer_arc, -math.pi * 0.38, math.pi * 0.38, 2)

    def _draw_apple_shadow(self, pos: GridPos) -> None:
        cx, cy = self._grid_to_center(pos)
        shadow_rect = pygame.Rect(
            cx - int(CELL_SIZE * 0.36),
            cy + int(CELL_SIZE * 0.22),
            int(CELL_SIZE * 0.72),
            int(CELL_SIZE * 0.26),
        )
        pygame.draw.ellipse(self._shadow_layer, SHADOW_RGBA, shadow_rect)

    def _draw_apple(self, pos: GridPos) -> None:
        cx, cy = self._grid_to_center(pos)
        apple_radius = int(CELL_SIZE * 0.38)
        self._draw_apple_icon(self.surface, (cx, cy + 2), radius=apple_radius)

    def _draw_tubular_path(
        self,
        target: pygame.Surface,
        points: list[tuple[int, int]],
        radius: int,
        color: tuple[int, int, int] | tuple[int, int, int, int],
    ) -> None:
        if not points:
            return

        for idx, center in enumerate(points):
            pygame.draw.circle(target, color, center, radius)
            if idx + 1 < len(points):
                next_center = points[idx + 1]
                self._draw_segment_bridge(target, center, next_center, radius, color)

    def _draw_segment_bridge(
        self,
        target: pygame.Surface,
        start: tuple[int, int],
        end: tuple[int, int],
        radius: int,
        color: tuple[int, int, int] | tuple[int, int, int, int],
    ) -> None:
        x1, y1 = start
        x2, y2 = end
        if x1 == x2:
            top = min(y1, y2)
            bridge = pygame.Rect(x1 - radius, top, radius * 2, abs(y2 - y1))
            pygame.draw.rect(target, color, bridge)
        elif y1 == y2:
            left = min(x1, x2)
            bridge = pygame.Rect(left, y1 - radius, abs(x2 - x1), radius * 2)
            pygame.draw.rect(target, color, bridge)
        else:
            pygame.draw.line(target, color, start, end, radius * 2)

    def _draw_snake_shadow(self, snake: Snake) -> None:
        shadow_offset_y = 4
        body_radius = int(CELL_SIZE * 0.41)
        shadow_points = [
            (cx, cy + shadow_offset_y)
            for cx, cy in (self._grid_to_center(seg) for seg in snake.segments)
        ]
        self._draw_tubular_path(self._shadow_layer, shadow_points, body_radius, SHADOW_RGBA)

    def _draw_snake(self, snake: Snake) -> None:
        if not snake.segments:
            return

        centers = [self._grid_to_center(seg) for seg in snake.segments]
        body_radius = int(CELL_SIZE * 0.41)

        self._draw_tubular_path(self.surface, centers, body_radius, SNAKE_BLUE)

        # Slightly fuller rounded head and directional cartoon eyes
        head_center = centers[0]
        pygame.draw.circle(self.surface, SNAKE_BLUE, head_center, body_radius + 1)
        self._draw_snake_eyes(head_center, snake.direction)

    def _draw_snake_eyes(
        self,
        head_center: tuple[int, int],
        direction: tuple[int, int],
    ) -> None:
        hx, hy = head_center
        dx, dy = direction
        if dx == 0 and dy == 0:
            dx = 1

        # Perpendicular vector places eyes symmetrically on both sides of the head
        perp_x, perp_y = -dy, dx
        forward_offset = 4
        side_offset = 7
        pupil_shift = 2

        eye_socket_r = 7
        sclera_r = 5
        pupil_r = 3

        for side in (-1, 1):
            eye_x = hx + dx * forward_offset + perp_x * side * side_offset
            eye_y = hy + dy * forward_offset + perp_y * side * side_offset

            pygame.draw.circle(self.surface, SNAKE_BLUE_DARK, (eye_x, eye_y), eye_socket_r)
            pygame.draw.circle(self.surface, EYE_WHITE, (eye_x, eye_y), sclera_r)

            pupil_x = eye_x + dx * pupil_shift
            pupil_y = eye_y + dy * pupil_shift
            pygame.draw.circle(self.surface, EYE_PUPIL, (pupil_x, pupil_y), pupil_r)

    def _draw_game_over_overlay(
        self,
        score: int,
        high_score: int,
        has_won: bool,
    ) -> None:
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        overlay.fill(OVERLAY_RGBA)
        self.surface.blit(overlay, (0, 0))

        card_width = 320
        card_height = 200
        card_rect = pygame.Rect(
            (WINDOW_WIDTH - card_width) // 2,
            HEADER_HEIGHT + (BOARD_HEIGHT + BORDER_SIZE * 2 - card_height) // 2,
            card_width,
            card_height,
        )
        pygame.draw.rect(self.surface, CARD_BG, card_rect, border_radius=12)
        pygame.draw.rect(self.surface, CARD_BORDER, card_rect, width=2, border_radius=12)

        title_label = "YOU WIN!" if has_won else "GAME OVER"
        title_surf = self._font_title.render(title_label, True, TEXT_WHITE)
        self.surface.blit(
            title_surf,
            (card_rect.centerx - title_surf.get_width() // 2, card_rect.top + 24),
        )

        stats_text = f"Skor: {score}   |   Terbaik: {high_score}"
        stats_surf = self._font_body.render(stats_text, True, TROPHY_GOLD)
        self.surface.blit(
            stats_surf,
            (card_rect.centerx - stats_surf.get_width() // 2, card_rect.top + 86),
        )

        hint_surf = self._font_hint.render(
            "Tekan SPASI atau ENTER untuk main lagi",
            True,
            TEXT_MUTED,
        )
        self.surface.blit(
            hint_surf,
            (card_rect.centerx - hint_surf.get_width() // 2, card_rect.bottom - 48),
        )
