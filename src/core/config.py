"""
Game configuration and constants
"""
import random

class GameConfig:
    """Main game configuration"""

    # Display settings
    SCREEN_WIDTH = 1280
    SCREEN_HEIGHT = 720
    FPS = 60
    TITLE = "Caribbean Pirates - Open World"

    # World generation settings
    WORLD_SEED = random.randint(0, 999999)
    WORLD_WIDTH = 10000  # World size in pixels
    WORLD_HEIGHT = 10000
    ISLAND_COUNT = 20
    MIN_ISLAND_SIZE = 200
    MAX_ISLAND_SIZE = 800
    MIN_ISLAND_DISTANCE = 500

    # Ship settings
    SHIP_BASE_SPEED = 100  # pixels per second
    SHIP_TURN_SPEED = 120  # degrees per second
    SHIP_ACCELERATION = 50
    SHIP_DECELERATION = 30
    MAX_SHIP_HEALTH = 100

    # Physics
    WATER_DRAG = 0.98
    WIND_FORCE_MULTIPLIER = 1.5

    # Combat
    CANNON_DAMAGE = 25
    CANNON_RANGE = 300
    CANNON_RELOAD_TIME = 2.0  # seconds
    CANNONBALL_SPEED = 400

    # Economy
    STARTING_GOLD = 1000

    # Camera
    CAMERA_SMOOTHNESS = 0.1

    # Colors (RGB)
    COLOR_OCEAN = (20, 105, 140)
    COLOR_DEEP_OCEAN = (10, 60, 90)
    COLOR_SAND = (238, 214, 175)
    COLOR_GRASS = (34, 139, 34)
    COLOR_MOUNTAIN = (139, 137, 137)
    COLOR_SHIP_PLAYER = (139, 69, 19)
    COLOR_SHIP_ENEMY = (178, 34, 34)
    COLOR_UI_TEXT = (255, 255, 255)
    COLOR_UI_BACKGROUND = (0, 0, 0, 180)

    @staticmethod
    def set_seed(seed: int):
        """Set the world generation seed"""
        GameConfig.WORLD_SEED = seed
        random.seed(seed)
