"""
Rendering system for the game
"""
import pygame
import math
from src.core.config import GameConfig
from src.world.world_generator import World
from src.world.island_generator import Island, IslandGenerator
from src.entities.ship import Ship
from src.systems.combat import CombatSystem
from src.ui.camera import Camera

class Renderer:
    """Handles all game rendering"""

    def __init__(self, surface: pygame.Surface):
        self.surface = surface
        self.island_generator = None

    def set_island_generator(self, generator: IslandGenerator):
        """Set the island generator for terrain rendering"""
        self.island_generator = generator

    def render_world(self, world: World, camera: Camera):
        """Render the entire world view"""
        # Clear screen with ocean color
        self.surface.fill(GameConfig.COLOR_DEEP_OCEAN)

        # Render ocean pattern
        self._render_ocean(camera)

        # Render islands
        for island in world.islands:
            self._render_island(island, camera)

    def _render_ocean(self, camera: Camera):
        """Render ocean with simple pattern"""
        # Simple gradient effect for ocean
        for y in range(0, self.surface.get_height(), 50):
            alpha = (y % 100) / 100.0
            color = (
                int(GameConfig.COLOR_OCEAN[0] * alpha + GameConfig.COLOR_DEEP_OCEAN[0] * (1 - alpha)),
                int(GameConfig.COLOR_OCEAN[1] * alpha + GameConfig.COLOR_DEEP_OCEAN[1] * (1 - alpha)),
                int(GameConfig.COLOR_OCEAN[2] * alpha + GameConfig.COLOR_DEEP_OCEAN[2] * (1 - alpha))
            )
            pygame.draw.line(self.surface, color, (0, y), (self.surface.get_width(), y), 2)

    def _render_island(self, island: Island, camera: Camera):
        """Render an island"""
        screen_x, screen_y = camera.world_to_screen(island.x, island.y)

        # Check if island is on screen
        if (screen_x < -island.size or screen_x > self.surface.get_width() + island.size or
            screen_y < -island.size or screen_y > self.surface.get_height() + island.size):
            return

        # Render island as circle with gradient
        radius = int(island.size / 2)

        # Sand beach
        pygame.draw.circle(self.surface, GameConfig.COLOR_SAND,
                         (int(screen_x), int(screen_y)), radius)

        # Grass/vegetation
        pygame.draw.circle(self.surface, GameConfig.COLOR_GRASS,
                         (int(screen_x), int(screen_y)), int(radius * 0.7))

        # Mountain peak if large enough
        if island.size > 400:
            pygame.draw.circle(self.surface, GameConfig.COLOR_MOUNTAIN,
                             (int(screen_x), int(screen_y)), int(radius * 0.3))

        # Port indicator
        if island.has_port:
            port_color = (100, 100, 100)
            pygame.draw.circle(self.surface, port_color,
                             (int(screen_x + radius * 0.6), int(screen_y)), 10)

        # Island name (if close enough)
        if radius > 50:
            font = pygame.font.Font(None, 20)
            text = font.render(island.name, True, (0, 0, 0))
            text_rect = text.get_rect(center=(int(screen_x), int(screen_y - radius - 20)))
            self.surface.blit(text, text_rect)

    def render_ship(self, ship: Ship, camera: Camera):
        """Render a ship"""
        screen_x, screen_y = camera.world_to_screen(ship.x, ship.y)

        # Ship color based on faction
        color = GameConfig.COLOR_SHIP_PLAYER if ship.is_player else GameConfig.COLOR_SHIP_ENEMY

        # Simple ship representation (triangle pointing in direction)
        size = 20 if ship.is_player else 15
        points = self._get_ship_points(screen_x, screen_y, ship.rotation, size)

        # Draw ship body
        pygame.draw.polygon(self.surface, color, points)
        pygame.draw.polygon(self.surface, (0, 0, 0), points, 2)

        # Sails (white rectangles)
        sail_color = (255, 255, 255)
        rad = math.radians(ship.rotation)
        sail_x = screen_x - math.sin(rad) * 5
        sail_y = screen_y + math.cos(rad) * 5
        sail_rect = pygame.Rect(sail_x - 3, sail_y - 8, 6, 16)
        pygame.draw.rect(self.surface, sail_color, sail_rect)

        # Health bar above ship
        if ship.health < ship.max_health:
            self._render_ship_health(screen_x, screen_y - 25, ship)

    def _get_ship_points(self, x: float, y: float, rotation: float, size: float):
        """Get triangle points for ship"""
        rad = math.radians(rotation)
        cos_r = math.cos(rad)
        sin_r = math.sin(rad)

        # Front point
        front = (x + cos_r * size, y + sin_r * size)

        # Back left
        back_left_angle = rad + math.radians(150)
        back_left = (x + math.cos(back_left_angle) * size * 0.7,
                    y + math.sin(back_left_angle) * size * 0.7)

        # Back right
        back_right_angle = rad - math.radians(150)
        back_right = (x + math.cos(back_right_angle) * size * 0.7,
                     y + math.sin(back_right_angle) * size * 0.7)

        return [front, back_left, back_right]

    def _render_ship_health(self, x: float, y: float, ship: Ship):
        """Render health bar above ship"""
        bar_width = 30
        bar_height = 4
        health_percent = ship.health / ship.max_health

        # Background
        bg_rect = pygame.Rect(x - bar_width/2, y, bar_width, bar_height)
        pygame.draw.rect(self.surface, (50, 50, 50), bg_rect)

        # Health
        health_rect = pygame.Rect(x - bar_width/2, y,
                                 int(bar_width * health_percent), bar_height)
        color = (0, 255, 0) if health_percent > 0.5 else (255, 255, 0) if health_percent > 0.25 else (255, 0, 0)
        pygame.draw.rect(self.surface, color, health_rect)

    def render_projectiles(self, combat_system: CombatSystem, camera: Camera):
        """Render all cannonballs"""
        for projectile in combat_system.get_projectiles():
            screen_x, screen_y = camera.world_to_screen(projectile.x, projectile.y)
            pygame.draw.circle(self.surface, (50, 50, 50),
                             (int(screen_x), int(screen_y)), 4)
            pygame.draw.circle(self.surface, (0, 0, 0),
                             (int(screen_x), int(screen_y)), 4, 1)

    def render_minimap(self, world: World, player_ship: Ship, camera: Camera):
        """Render minimap in corner"""
        minimap_size = 200
        minimap_x = self.surface.get_width() - minimap_size - 10
        minimap_y = self.surface.get_height() - minimap_size - 10

        # Background
        minimap_rect = pygame.Rect(minimap_x, minimap_y, minimap_size, minimap_size)
        pygame.draw.rect(self.surface, (0, 0, 50, 200), minimap_rect)
        pygame.draw.rect(self.surface, (255, 255, 255), minimap_rect, 2)

        # Scale
        scale_x = minimap_size / GameConfig.WORLD_WIDTH
        scale_y = minimap_size / GameConfig.WORLD_HEIGHT

        # Islands
        for island in world.islands:
            mini_x = minimap_x + island.x * scale_x
            mini_y = minimap_y + island.y * scale_y
            mini_radius = max(2, int(island.size * scale_x / 2))
            pygame.draw.circle(self.surface, (100, 200, 100),
                             (int(mini_x), int(mini_y)), mini_radius)

        # Player position
        player_mini_x = minimap_x + player_ship.x * scale_x
        player_mini_y = minimap_y + player_ship.y * scale_y
        pygame.draw.circle(self.surface, (255, 0, 0),
                         (int(player_mini_x), int(player_mini_y)), 3)
