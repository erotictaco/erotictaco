"""
Camera system for following player
"""
from src.core.config import GameConfig
from src.utils.math_utils import lerp

class Camera:
    """Camera that follows the player"""

    def __init__(self, width: int, height: int):
        self.x = 0
        self.y = 0
        self.width = width
        self.height = height
        self.target_x = 0
        self.target_y = 0

    def follow(self, target_x: float, target_y: float):
        """Set camera to follow a target"""
        self.target_x = target_x - self.width / 2
        self.target_y = target_y - self.height / 2

    def update(self, dt: float):
        """Smooth camera movement"""
        self.x = lerp(self.x, self.target_x, GameConfig.CAMERA_SMOOTHNESS)
        self.y = lerp(self.y, self.target_y, GameConfig.CAMERA_SMOOTHNESS)

    def apply(self, x: float, y: float) -> tuple:
        """Convert world coordinates to screen coordinates"""
        return (x - self.x, y - self.y)

    def world_to_screen(self, x: float, y: float) -> tuple:
        """Convert world position to screen position"""
        return self.apply(x, y)

    def screen_to_world(self, screen_x: float, screen_y: float) -> tuple:
        """Convert screen position to world position"""
        return (screen_x + self.x, screen_y + self.y)
