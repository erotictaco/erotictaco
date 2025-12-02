"""
Noise generation utilities for procedural generation
"""
from opensimplex import OpenSimplex

class NoiseGenerator:
    """Wrapper for noise generation"""

    def __init__(self, seed: int):
        self.generator = OpenSimplex(seed=seed)

    def get(self, x: float, y: float, scale: float = 1.0) -> float:
        """
        Get noise value at position (x, y)
        Returns value between -1 and 1
        """
        return self.generator.noise2(x * scale, y * scale)

    def get_normalized(self, x: float, y: float, scale: float = 1.0) -> float:
        """
        Get normalized noise value (0 to 1)
        """
        return (self.get(x, y, scale) + 1) / 2

    def get_octaves(self, x: float, y: float, octaves: int = 4,
                    persistence: float = 0.5, lacunarity: float = 2.0) -> float:
        """
        Get noise with multiple octaves for more detailed terrain
        """
        total = 0
        frequency = 1
        amplitude = 1
        max_value = 0

        for _ in range(octaves):
            total += self.get(x * frequency, y * frequency) * amplitude
            max_value += amplitude
            amplitude *= persistence
            frequency *= lacunarity

        return total / max_value
