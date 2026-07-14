"""
=========================================
Chicken Crossing
settings.py
-----------------------------------------
Semua konfigurasi game disimpan di sini.
=========================================
"""

# ==================================================
# WINDOW
# ==================================================

SCREEN_WIDTH = 768          # 12 tile
SCREEN_HEIGHT = 640         # 10 tile

FPS = 60

GAME_TITLE = "Chicken Crossing"


# ==================================================
# TILE MAP
# ==================================================

TILE_SIZE = 64

ROWS = SCREEN_HEIGHT // TILE_SIZE
COLS = SCREEN_WIDTH // TILE_SIZE


# ==================================================
# MAP
# ==================================================

# Baris Finish
FINISH_ROW = 0

# Rumput atas
TOP_GRASS_ROWS = 1

# Jalan
ROAD_ROWS = 8

# Rumput bawah
BOTTOM_GRASS_ROWS = 1


# ==================================================
# PLAYER
# ==================================================

PLAYER_SIZE = 56

PLAYER_START_COL = COLS // 2
PLAYER_START_ROW = ROWS - 1

# Delay gerakan normal (ms)
NORMAL_MOVE_DELAY = 120

# Delay saat Speed Boost aktif
BOOST_MOVE_DELAY = 60


# ==================================================
# VEHICLE
# ==================================================

CAR_WIDTH = 64
CAR_HEIGHT = 48

TRUCK_WIDTH = 90
TRUCK_HEIGHT = 52

# Kecepatan dasar kendaraan
BASE_CAR_SPEED = 4


# ==================================================
# LEVEL
# ==================================================

START_LEVEL = 1

MAX_LEVEL = 5

# Score yang dibutuhkan untuk naik level
LEVEL_TARGET_SCORE = 100

# Penambahan score setiap mencapai finish
FINISH_SCORE = 100


# ==================================================
# PLAYER
# ==================================================

START_LIVES = 3

MAX_LIVES = 5

START_SCORE = 0


# ==================================================
# POWER UP
# ==================================================

# Lama efek Speed Boost / Shield (ms)
POWERUP_DURATION = 5000

# Peluang spawn power up (akan digunakan nanti)
POWERUP_CHANCE = 25


# ==================================================
# COLORS
# ==================================================

WHITE = (255, 255, 255)

BLACK = (0, 0, 0)

RED = (220, 50, 50)

GREEN = (50, 180, 75)

GRAY = (120, 120, 120)

YELLOW = (255, 220, 0)

BLUE = (60, 120, 255)


# ==================================================
# FONT
# ==================================================

FONT_NAME = "Arial"

FONT_SIZE = 28

BIG_FONT_SIZE = 48


# ==================================================
# ASSET PATH
# ==================================================

IMAGE_PATH = "assets/images"

PLAYER_PATH = f"{IMAGE_PATH}/player"

CAR_PATH = f"{IMAGE_PATH}/cars"

TILE_PATH = f"{IMAGE_PATH}/tiles"

UI_PATH = f"{IMAGE_PATH}/ui"


# ==================================================
# PLAYER IMAGES
# ==================================================

PLAYER_IDLE = f"{PLAYER_PATH}/chicken.png"

PLAYER_WALK1 = f"{PLAYER_PATH}/chicken_walk1.png"

PLAYER_WALK2 = f"{PLAYER_PATH}/chicken_walk2.png"


# ==================================================
# CAR IMAGES
# ==================================================

CAR_RED = f"{CAR_PATH}/car_red.png"

CAR_BLUE = f"{CAR_PATH}/car_blue.png"

TRUCK = f"{CAR_PATH}/truck.png"


# ==================================================
# TILE IMAGES
# ==================================================

GRASS = f"{TILE_PATH}/grass.png"

ROAD = f"{TILE_PATH}/road.png"

FINISH = f"{TILE_PATH}/finish.png"


# ==================================================
# UI IMAGES
# ==================================================

HEART = f"{UI_PATH}/heart.png"

SHIELD = f"{UI_PATH}/shield.png"

SPEED = f"{UI_PATH}/speed.png"

LOGO = f"{UI_PATH}/logo.png"

# ==========================================
# GAME
# ==========================================

START_LIVES = 3

START_LEVEL = 1

START_SCORE = 0

MAX_LEVEL = 5