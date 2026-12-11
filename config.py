from pathlib import Path

# Grid and layout dimensions (classic 17x15 board)
GRID_COLS: int = 17
GRID_ROWS: int = 15
CELL_SIZE: int = 32

HEADER_HEIGHT: int = 64
BORDER_SIZE: int = 24

BOARD_WIDTH: int = GRID_COLS * CELL_SIZE
BOARD_HEIGHT: int = GRID_ROWS * CELL_SIZE
WINDOW_WIDTH: int = BOARD_WIDTH + BORDER_SIZE * 2
WINDOW_HEIGHT: int = HEADER_HEIGHT + BOARD_HEIGHT + BORDER_SIZE * 2

WINDOW_TITLE: str = "Snake Apple"

# Timing
FPS: int = 60
MOVE_INTERVAL_MS: int = 105

# Color palette
HEADER_BG: tuple[int, int, int] = (74, 117, 44)         # #4A752C
FRAME_BG: tuple[int, int, int] = (87, 138, 52)          # #578A34
GRID_LIGHT: tuple[int, int, int] = (170, 215, 81)       # #AAD751
GRID_DARK: tuple[int, int, int] = (162, 209, 73)        # #A2D149

SNAKE_BLUE: tuple[int, int, int] = (69, 115, 232)       # #4573E8
SNAKE_BLUE_DARK: tuple[int, int, int] = (52, 92, 198)
EYE_WHITE: tuple[int, int, int] = (255, 255, 255)
EYE_PUPIL: tuple[int, int, int] = (25, 40, 85)

APPLE_RED: tuple[int, int, int] = (231, 71, 29)
APPLE_HIGHLIGHT: tuple[int, int, int] = (255, 165, 145)
APPLE_STEM: tuple[int, int, int] = (115, 72, 36)
APPLE_LEAF: tuple[int, int, int] = (102, 187, 68)

TROPHY_GOLD: tuple[int, int, int] = (245, 194, 48)
TROPHY_SHADE: tuple[int, int, int] = (212, 155, 24)

TEXT_WHITE: tuple[int, int, int] = (255, 255, 255)
TEXT_MUTED: tuple[int, int, int] = (215, 232, 205)
SHADOW_RGBA: tuple[int, int, int, int] = (46, 82, 26, 75)
OVERLAY_RGBA: tuple[int, int, int, int] = (22, 36, 14, 175)
CARD_BG: tuple[int, int, int] = (74, 117, 44)
CARD_BORDER: tuple[int, int, int] = (170, 215, 81)

# Audio configuration
AUDIO_SAMPLE_RATE: int = 22050
AUDIO_CHANNELS: int = 1
AUDIO_BUFFER_SIZE: int = 512

# Persistence
BASE_DIR: Path = Path(__file__).resolve().parent
HIGH_SCORE_FILE: Path = BASE_DIR / "high_score.json"

# Direction vectors (col_delta, row_delta)
DIR_UP: tuple[int, int] = (0, -1)
DIR_DOWN: tuple[int, int] = (0, 1)
DIR_LEFT: tuple[int, int] = (-1, 0)
DIR_RIGHT: tuple[int, int] = (1, 0)
