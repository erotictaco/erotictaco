"""
Main game class and loop
"""
import pygame
import sys
from src.core.config import GameConfig
from src.core.renderer import Renderer
from src.world.world_generator import WorldGenerator
from src.world.island_generator import IslandGenerator
from src.entities.ship import Ship
from src.systems.combat import CombatSystem
from src.systems.trading import Economy
from src.ui.camera import Camera
from src.ui.hud import HUD

class Game:
    """Main game class"""

    def __init__(self):
        pygame.init()

        # Display
        self.screen = pygame.display.set_mode(
            (GameConfig.SCREEN_WIDTH, GameConfig.SCREEN_HEIGHT)
        )
        pygame.display.set_caption(GameConfig.TITLE)
        self.clock = pygame.time.Clock()
        self.running = True

        # Systems
        self.renderer = Renderer(self.screen)
        self.camera = Camera(GameConfig.SCREEN_WIDTH, GameConfig.SCREEN_HEIGHT)
        self.hud = HUD(GameConfig.SCREEN_WIDTH, GameConfig.SCREEN_HEIGHT)
        self.combat_system = CombatSystem()
        self.economy = Economy()

        # World
        self.world = None
        self.player_ship = None
        self.enemy_ships = []

        # State
        self.show_minimap = True
        self.paused = False

    def initialize(self, seed: int = None):
        """Initialize the game world"""
        print("Generating world...")

        # Generate world
        generator = WorldGenerator(seed)
        self.world = generator.generate()

        # Set up renderer
        island_gen = IslandGenerator(self.world.seed)
        self.renderer.set_island_generator(island_gen)

        # Create player ship at center
        self.player_ship = Ship(
            GameConfig.WORLD_WIDTH / 2,
            GameConfig.WORLD_HEIGHT / 2,
            faction='player'
        )

        # Initialize economy with ports
        for island in self.world.islands:
            if island.has_port:
                self.economy.add_port(island)

        # Spawn some enemy ships
        self._spawn_enemy_ships(5)

        print("World ready!")

    def _spawn_enemy_ships(self, count: int):
        """Spawn enemy ships around the world"""
        import random
        for i in range(count):
            x = random.uniform(500, GameConfig.WORLD_WIDTH - 500)
            y = random.uniform(500, GameConfig.WORLD_HEIGHT - 500)
            enemy = Ship(x, y, faction='enemy')
            enemy.set_sail(0.5)  # Half sails
            enemy.rotation = random.uniform(0, 360)
            self.enemy_ships.append(enemy)

    def run(self):
        """Main game loop"""
        while self.running:
            dt = self.clock.tick(GameConfig.FPS) / 1000.0  # Delta time in seconds

            self.handle_events()

            if not self.paused:
                self.update(dt)

            self.render()

        pygame.quit()
        sys.exit()

    def handle_events(self):
        """Handle input events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_m:
                    self.show_minimap = not self.show_minimap
                elif event.key == pygame.K_p:
                    self.paused = not self.paused
                elif event.key == pygame.K_SPACE:
                    # Full stop
                    self.player_ship.set_sail(0)
                elif event.key == pygame.K_a:
                    # Fire left cannons
                    self.combat_system.fire_broadside(self.player_ship, 'left')
                elif event.key == pygame.K_d:
                    # Fire right cannons
                    self.combat_system.fire_broadside(self.player_ship, 'right')

    def update(self, dt: float):
        """Update game state"""
        # Handle continuous input
        keys = pygame.key.get_pressed()

        # Steering
        if keys[pygame.K_LEFT]:
            self.player_ship.steer(-1, dt)
        if keys[pygame.K_RIGHT]:
            self.player_ship.steer(1, dt)

        # Sail control
        if keys[pygame.K_w]:
            current_sail = self.player_ship.target_speed / self.player_ship.max_speed
            self.player_ship.set_sail(min(1.0, current_sail + 0.5 * dt))
        if keys[pygame.K_s]:
            current_sail = self.player_ship.target_speed / self.player_ship.max_speed
            self.player_ship.set_sail(max(0.0, current_sail - 0.5 * dt))

        # Update world
        self.world.update_wind(dt)

        # Update player ship
        self.player_ship.update(dt, self.world.wind_direction, self.world.wind_strength)

        # Update enemy ships
        for enemy in self.enemy_ships:
            enemy.update(dt, self.world.wind_direction, self.world.wind_strength)

            # Simple AI: occasionally change direction
            import random
            if random.random() < 0.01:
                enemy.steer(random.choice([-1, 1]), dt * 10)

        # Update combat
        all_ships = [self.player_ship] + self.enemy_ships
        self.combat_system.update(dt, all_ships)

        # Remove destroyed ships
        self.enemy_ships = [ship for ship in self.enemy_ships if not ship.is_destroyed]

        # Update camera to follow player
        self.camera.follow(self.player_ship.x, self.player_ship.y)
        self.camera.update(dt)

        # Discover regions as player explores
        self.world.discover_region(self.player_ship.x, self.player_ship.y)

    def render(self):
        """Render everything"""
        # World
        self.renderer.render_world(self.world, self.camera)

        # Ships
        for enemy in self.enemy_ships:
            self.renderer.render_ship(enemy, self.camera)
        self.renderer.render_ship(self.player_ship, self.camera)

        # Combat
        self.renderer.render_projectiles(self.combat_system, self.camera)

        # UI
        self.hud.render(self.screen, self.player_ship, self.world, self.economy)

        # Minimap
        if self.show_minimap:
            self.renderer.render_minimap(self.world, self.player_ship, self.camera)

        # Paused overlay
        if self.paused:
            font = pygame.font.Font(None, 72)
            text = font.render("PAUSED", True, (255, 255, 255))
            text_rect = text.get_rect(center=(GameConfig.SCREEN_WIDTH // 2,
                                             GameConfig.SCREEN_HEIGHT // 2))
            self.screen.blit(text, text_rect)

        pygame.display.flip()
