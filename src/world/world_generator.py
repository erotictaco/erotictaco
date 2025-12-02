"""
Main world generation system
"""
import random
import math
from typing import List, Tuple
from src.world.island_generator import Island, IslandGenerator
from src.core.config import GameConfig

class World:
    """Represents the entire game world"""

    def __init__(self, seed: int):
        self.seed = seed
        self.width = GameConfig.WORLD_WIDTH
        self.height = GameConfig.WORLD_HEIGHT
        self.islands: List[Island] = []
        self.wind_direction = 0.0  # degrees
        self.wind_strength = 0.5  # 0-1
        self.discovered_regions = set()  # Track explored areas

    def update_wind(self, dt: float):
        """Update wind patterns"""
        # Slowly change wind direction
        self.wind_direction += random.uniform(-10, 10) * dt
        self.wind_direction = self.wind_direction % 360

        # Vary wind strength
        self.wind_strength += random.uniform(-0.1, 0.1) * dt
        self.wind_strength = max(0.2, min(1.0, self.wind_strength))

    def get_island_at(self, x: float, y: float) -> Island:
        """Get island at position, or None"""
        for island in self.islands:
            if island.contains_point(x, y):
                return island
        return None

    def is_land(self, x: float, y: float) -> bool:
        """Check if position is on land"""
        return self.get_island_at(x, y) is not None

    def discover_region(self, x: float, y: float, radius: float = 500):
        """Mark a region as discovered (for fog of war)"""
        # Use grid-based discovery
        grid_size = 100
        gx = int(x // grid_size)
        gy = int(y // grid_size)

        # Discover surrounding cells
        cells = int(radius // grid_size) + 1
        for dx in range(-cells, cells + 1):
            for dy in range(-cells, cells + 1):
                self.discovered_regions.add((gx + dx, gy + dy))

    def is_discovered(self, x: float, y: float) -> bool:
        """Check if position has been discovered"""
        grid_size = 100
        gx = int(x // grid_size)
        gy = int(y // grid_size)
        return (gx, gy) in self.discovered_regions


class WorldGenerator:
    """Generates the complete game world"""

    def __init__(self, seed: int = None):
        if seed is None:
            seed = GameConfig.WORLD_SEED
        self.seed = seed
        random.seed(seed)

    def generate(self) -> World:
        """Generate a complete world"""
        world = World(self.seed)

        # Generate islands
        island_gen = IslandGenerator(self.seed)
        world.islands = island_gen.generate_islands()

        # Set initial wind
        world.wind_direction = random.uniform(0, 360)
        world.wind_strength = random.uniform(0.4, 0.8)

        print(f"World generated with {len(world.islands)} islands")
        return world
