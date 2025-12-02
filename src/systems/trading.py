"""
Trading and economy system
"""
import random
from typing import Dict
from src.world.island_generator import Island
from src.core.config import GameConfig

class Port:
    """Port for trading"""

    def __init__(self, island: Island):
        self.island = island
        self.name = island.name
        self.inventory = self._generate_inventory()
        self.prices = self._generate_prices()

    def _generate_inventory(self) -> Dict[str, int]:
        """Generate port inventory"""
        return {
            'rum': random.randint(50, 200),
            'sugar': random.randint(30, 150),
            'wood': random.randint(40, 180),
            'cannon': random.randint(5, 20),
            'food': random.randint(60, 200),
            'cloth': random.randint(20, 100)
        }

    def _generate_prices(self) -> Dict[str, int]:
        """Generate prices with variation"""
        base_prices = {
            'rum': 10,
            'sugar': 8,
            'wood': 5,
            'cannon': 50,
            'food': 3,
            'cloth': 12
        }

        # Add random variation
        prices = {}
        for item, base_price in base_prices.items():
            variation = random.uniform(0.7, 1.3)
            prices[item] = int(base_price * variation)

        return prices

    def buy_from_player(self, item: str, quantity: int) -> int:
        """Player sells to port, returns total cost"""
        if item not in self.prices:
            return 0

        cost = self.prices[item] * quantity
        self.inventory[item] = self.inventory.get(item, 0) + quantity
        return cost

    def sell_to_player(self, item: str, quantity: int) -> int:
        """Player buys from port, returns total cost"""
        if item not in self.inventory or self.inventory[item] < quantity:
            return -1  # Not enough stock

        cost = self.prices[item] * quantity
        self.inventory[item] -= quantity
        return cost


class Economy:
    """Manages the game economy"""

    def __init__(self):
        self.ports: Dict[Island, Port] = {}
        self.player_gold = GameConfig.STARTING_GOLD

    def add_port(self, island: Island):
        """Add a port to the economy"""
        if island.has_port:
            self.ports[island] = Port(island)

    def get_port(self, island: Island) -> Port:
        """Get port at island"""
        return self.ports.get(island)

    def trade(self, port: Port, item: str, quantity: int, buying: bool) -> bool:
        """
        Execute a trade
        buying: True if player is buying, False if selling
        """
        if buying:
            cost = port.sell_to_player(item, quantity)
            if cost < 0:
                return False  # Not enough stock
            if self.player_gold < cost:
                return False  # Not enough money
            self.player_gold -= cost
        else:
            cost = port.buy_from_player(item, quantity)
            self.player_gold += cost

        return True
