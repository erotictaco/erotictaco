"""
Island generation system
"""
import random
import math
from typing import List, Tuple
from src.utils.noise import NoiseGenerator
from src.core.config import GameConfig

class Island:
    """Represents an island in the game world"""

    def __init__(self, x: float, y: float, size: float, seed: int):
        self.x = x
        self.y = y
        self.size = size
        self.seed = seed
        self.has_port = random.random() < 0.4  # 40% chance of having a port
        self.name = self._generate_name()
        self.biome = random.choice(['tropical', 'volcanic', 'coral'])
        self.resources = self._generate_resources()

    def _generate_name(self) -> str:
        """Generate a random Caribbean-style island name"""
        prefixes = ['Port', 'San', 'Saint', 'Isla', 'Bay of', 'Cape']
        names = ['Royal', 'Fortune', 'Tortuga', 'Nassau', 'Providence',
                 'Havana', 'Kingston', 'Barbados', 'Martinique', 'Guadeloupe']
        return f"{random.choice(prefixes)} {random.choice(names)}"

    def _generate_resources(self) -> dict:
        """Generate resources available on this island"""
        return {
            'wood': random.randint(50, 200),
            'food': random.randint(30, 150),
            'metal': random.randint(10, 80)
        }

    def distance_to(self, x: float, y: float) -> float:
        """Calculate distance to a point"""
        return math.sqrt((self.x - x) ** 2 + (self.y - y) ** 2)

    def contains_point(self, x: float, y: float) -> bool:
        """Check if a point is inside this island"""
        return self.distance_to(x, y) <= self.size / 2


class IslandGenerator:
    """Generates islands for the game world"""

    def __init__(self, seed: int):
        self.seed = seed
        random.seed(seed)
        self.noise = NoiseGenerator(seed)

    def generate_islands(self) -> List[Island]:
        """Generate all islands for the world"""
        islands = []
        attempts = 0
        max_attempts = GameConfig.ISLAND_COUNT * 10

        while len(islands) < GameConfig.ISLAND_COUNT and attempts < max_attempts:
            attempts += 1

            # Random position in world
            x = random.uniform(500, GameConfig.WORLD_WIDTH - 500)
            y = random.uniform(500, GameConfig.WORLD_HEIGHT - 500)
            size = random.uniform(GameConfig.MIN_ISLAND_SIZE,
                                GameConfig.MAX_ISLAND_SIZE)

            # Check if too close to other islands
            if self._is_valid_position(x, y, size, islands):
                island = Island(x, y, size, self.seed + len(islands))
                islands.append(island)

        return islands

    def _is_valid_position(self, x: float, y: float, size: float,
                          existing_islands: List[Island]) -> bool:
        """Check if island position is valid (not overlapping)"""
        for island in existing_islands:
            distance = island.distance_to(x, y)
            min_distance = (island.size + size) / 2 + GameConfig.MIN_ISLAND_DISTANCE
            if distance < min_distance:
                return False
        return True

    def get_height_at(self, island: Island, x: float, y: float) -> float:
        """Get terrain height at position for an island (0-1)"""
        # Distance from island center
        dx = x - island.x
        dy = y - island.y
        dist = math.sqrt(dx * dx + dy * dy)
        radius = island.size / 2

        if dist > radius:
            return 0.0  # Water

        # Radial falloff
        radial_factor = 1.0 - (dist / radius) ** 2

        # Add noise for terrain detail
        noise_val = self.noise.get_octaves(x / 50, y / 50, octaves=3)
        noise_val = (noise_val + 1) / 2  # Normalize to 0-1

        # Combine radial and noise
        height = radial_factor * 0.7 + noise_val * 0.3

        return max(0, min(1, height))
