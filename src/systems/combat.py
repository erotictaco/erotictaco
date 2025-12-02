"""
Combat system - projectiles and damage
"""
import math
from typing import List
from src.core.config import GameConfig
from src.utils.math_utils import distance

class Cannonball:
    """Represents a cannonball projectile"""

    def __init__(self, x: float, y: float, angle: float, owner):
        self.x = x
        self.y = y
        self.angle = angle
        self.owner = owner
        self.damage = GameConfig.CANNON_DAMAGE
        self.speed = GameConfig.CANNONBALL_SPEED
        self.lifetime = 3.0  # seconds
        self.active = True

        # Velocity
        rad = math.radians(angle)
        self.velocity_x = math.cos(rad) * self.speed
        self.velocity_y = math.sin(rad) * self.speed

    def update(self, dt: float):
        """Update cannonball position"""
        if not self.active:
            return

        self.x += self.velocity_x * dt
        self.y += self.velocity_y * dt
        self.lifetime -= dt

        if self.lifetime <= 0:
            self.active = False

    def check_collision(self, ship) -> bool:
        """Check if cannonball hit a ship"""
        if not self.active or ship == self.owner:
            return False

        dist = distance(self.x, self.y, ship.x, ship.y)
        if dist < 25:  # Hit radius
            ship.take_damage(self.damage)
            self.active = False
            return True
        return False


class CombatSystem:
    """Manages all combat interactions"""

    def __init__(self):
        self.projectiles: List[Cannonball] = []

    def update(self, dt: float, ships: List):
        """Update all combat elements"""
        # Update projectiles
        for proj in self.projectiles[:]:
            proj.update(dt)

            # Check collisions with ships
            for ship in ships:
                if proj.check_collision(ship):
                    break

            # Remove inactive projectiles
            if not proj.active:
                self.projectiles.remove(proj)

    def fire_broadside(self, ship, side: str):
        """Fire ship's cannons"""
        if ship.fire_cannons(side):
            # Create cannonballs
            positions = ship.get_cannon_positions(side)
            for x, y, angle in positions:
                cannonball = Cannonball(x, y, angle, ship)
                self.projectiles.append(cannonball)
            return True
        return False

    def get_projectiles(self) -> List[Cannonball]:
        """Get all active projectiles"""
        return [p for p in self.projectiles if p.active]
