"""
HUD and UI rendering
"""
import pygame
from src.core.config import GameConfig

class HUD:
    """Heads-up display for player information"""

    def __init__(self, screen_width: int, screen_height: int):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.font = None
        self.small_font = None

    def initialize(self):
        """Initialize fonts"""
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)

    def render(self, surface: pygame.Surface, player_ship, world, economy):
        """Render HUD elements"""
        if not self.font:
            self.initialize()

        # Ship health bar
        self._render_health_bar(surface, player_ship, 10, 10)

        # Ship speed
        speed_text = f"Speed: {int(player_ship.speed)}"
        self._render_text(surface, speed_text, 10, 50)

        # Wind info
        wind_text = f"Wind: {int(world.wind_direction)}° @ {int(world.wind_strength * 100)}%"
        self._render_text(surface, wind_text, 10, 80)

        # Position
        pos_text = f"Pos: ({int(player_ship.x)}, {int(player_ship.y)})"
        self._render_text(surface, pos_text, 10, 110, small=True)

        # Ammunition
        ammo_text = f"Ammo: {player_ship.ammunition}"
        self._render_text(surface, ammo_text, 10, 140)

        # Gold
        gold_text = f"Gold: {economy.player_gold}"
        self._render_text(surface, gold_text, self.screen_width - 200, 10)

        # Controls help
        self._render_controls(surface)

    def _render_health_bar(self, surface: pygame.Surface, ship, x: int, y: int):
        """Render ship health bar"""
        bar_width = 200
        bar_height = 20
        health_percent = ship.health / ship.max_health

        # Background
        bg_rect = pygame.Rect(x, y, bar_width, bar_height)
        pygame.draw.rect(surface, (50, 50, 50), bg_rect)

        # Health
        health_rect = pygame.Rect(x, y, int(bar_width * health_percent), bar_height)
        color = (0, 255, 0) if health_percent > 0.5 else (255, 255, 0) if health_percent > 0.25 else (255, 0, 0)
        pygame.draw.rect(surface, color, health_rect)

        # Border
        pygame.draw.rect(surface, (255, 255, 255), bg_rect, 2)

        # Text
        text = f"Hull: {int(ship.health)}/{int(ship.max_health)}"
        self._render_text(surface, text, x + 5, y + 2, small=True)

    def _render_text(self, surface: pygame.Surface, text: str, x: int, y: int, small: bool = False):
        """Render text with shadow"""
        font = self.small_font if small else self.font

        # Shadow
        shadow = font.render(text, True, (0, 0, 0))
        surface.blit(shadow, (x + 2, y + 2))

        # Text
        text_surface = font.render(text, True, GameConfig.COLOR_UI_TEXT)
        surface.blit(text_surface, (x, y))

    def _render_controls(self, surface: pygame.Surface):
        """Render control hints"""
        controls = [
            "Arrow Keys: Steer",
            "W/S: Sails Up/Down",
            "A/D: Fire Cannons",
            "Space: Full Stop",
            "M: Toggle Map"
        ]

        y = self.screen_height - 150
        for control in controls:
            self._render_text(surface, control, 10, y, small=True)
            y += 25
