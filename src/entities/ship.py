"""
Ship entity and physics
"""
import math
from typing import Tuple
from src.core.config import GameConfig
from src.utils.math_utils import *

class Ship:
    """Base ship class with physics and stats"""

    def __init__(self, x: float, y: float, faction: str = 'player'):
        # Position and movement
        self.x = x
        self.y = y
        self.rotation = 0.0  # degrees, 0 = east
        self.velocity_x = 0.0
        self.velocity_y = 0.0
        self.speed = 0.0
        self.target_speed = 0.0

        # Stats
        self.faction = faction
        self.max_health = GameConfig.MAX_SHIP_HEALTH
        self.health = self.max_health
        self.max_speed = GameConfig.SHIP_BASE_SPEED
        self.turn_speed = GameConfig.SHIP_TURN_SPEED
        self.cargo_capacity = 100
        self.cargo = {}

        # Combat
        self.cannons_left = 4
        self.cannons_right = 4
        self.cannon_reload_timer = 0.0
        self.ammunition = 50

        # Status
        self.is_player = (faction == 'player')
        self.is_destroyed = False
        self.is_docked = False

    def update(self, dt: float, wind_dir: float, wind_strength: float):
        """Update ship physics"""
        if self.is_destroyed:
            return

        # Update reload timer
        if self.cannon_reload_timer > 0:
            self.cannon_reload_timer -= dt

        # Speed control (sail adjustment)
        speed_diff = self.target_speed - self.speed
        if abs(speed_diff) > 0.01:
            accel = GameConfig.SHIP_ACCELERATION if speed_diff > 0 else GameConfig.SHIP_DECELERATION
            self.speed = move_towards(self.speed, self.target_speed, accel * dt)

        # Calculate wind effect
        wind_factor = self._calculate_wind_effect(wind_dir, wind_strength)
        effective_speed = self.speed * wind_factor

        # Update velocity based on rotation
        rad = math.radians(self.rotation)
        self.velocity_x = math.cos(rad) * effective_speed
        self.velocity_y = math.sin(rad) * effective_speed

        # Apply water drag
        self.velocity_x *= GameConfig.WATER_DRAG
        self.velocity_y *= GameConfig.WATER_DRAG

        # Update position
        self.x += self.velocity_x * dt
        self.y += self.velocity_y * dt

    def _calculate_wind_effect(self, wind_dir: float, wind_strength: float) -> float:
        """Calculate how wind affects ship speed based on direction"""
        # Angle difference between ship and wind
        angle_diff = abs(normalize_angle(self.rotation - wind_dir))

        # Sailing with wind (0-45 deg): 100% + bonus
        # Beam reach (45-135 deg): 80-100%
        # Against wind (135-180 deg): 30-50%

        if angle_diff <= 45:
            # Downwind - best speed
            return 1.0 + (wind_strength * 0.5)
        elif angle_diff <= 90:
            # Beam reach - good speed
            return 0.9 + (wind_strength * 0.3)
        elif angle_diff <= 135:
            # Broad reach
            return 0.7 + (wind_strength * 0.2)
        else:
            # Upwind - poor speed
            return 0.3 + (wind_strength * 0.2)

    def steer(self, direction: int, dt: float):
        """
        Steer the ship
        direction: -1 for left, 1 for right
        """
        self.rotation += direction * self.turn_speed * dt
        self.rotation = self.rotation % 360

    def set_sail(self, sail_level: float):
        """
        Set sail level (0 to 1)
        0 = no sails, 1 = full sails
        """
        self.target_speed = clamp(sail_level, 0, 1) * self.max_speed

    def fire_cannons(self, side: str) -> bool:
        """
        Fire cannons (left or right side)
        Returns True if fired successfully
        """
        if self.cannon_reload_timer > 0 or self.ammunition <= 0:
            return False

        cannon_count = self.cannons_left if side == 'left' else self.cannons_right
        if cannon_count <= 0:
            return False

        # Fire!
        self.cannon_reload_timer = GameConfig.CANNON_RELOAD_TIME
        self.ammunition -= cannon_count
        return True

    def get_cannon_positions(self, side: str) -> list:
        """Get world positions of cannons for projectile spawning"""
        positions = []
        cannon_count = self.cannons_left if side == 'left' else self.cannons_right

        # Side offset
        offset_angle = self.rotation + (90 if side == 'left' else -90)
        offset_rad = math.radians(offset_angle)
        offset_dist = 15

        for i in range(cannon_count):
            # Spread cannons along ship length
            forward_offset = (i - cannon_count / 2) * 10
            forward_rad = math.radians(self.rotation)

            x = self.x + math.cos(offset_rad) * offset_dist + math.cos(forward_rad) * forward_offset
            y = self.y + math.sin(offset_rad) * offset_dist + math.sin(forward_rad) * forward_offset

            positions.append((x, y, offset_angle))

        return positions

    def take_damage(self, damage: float):
        """Apply damage to ship"""
        self.health -= damage
        if self.health <= 0:
            self.health = 0
            self.is_destroyed = True

    def repair(self, amount: float):
        """Repair ship"""
        self.health = min(self.health + amount, self.max_health)

    def get_bounds(self) -> Tuple[float, float, float, float]:
        """Get ship bounding box (for collision detection)"""
        size = 30
        return (self.x - size/2, self.y - size/2, size, size)
