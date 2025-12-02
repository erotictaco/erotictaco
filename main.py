#!/usr/bin/env python3
"""
Caribbean Pirates - Open World Pirate Game
Main entry point
"""
import sys
import argparse
from src.core.game import Game
from src.core.config import GameConfig

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description='Caribbean Pirates - Open World Game')
    parser.add_argument('--seed', type=int, default=None,
                       help='World generation seed (default: random)')
    parser.add_argument('--islands', type=int, default=20,
                       help='Number of islands to generate (default: 20)')
    args = parser.parse_args()

    # Apply configuration
    if args.seed is not None:
        GameConfig.set_seed(args.seed)
    if args.islands:
        GameConfig.ISLAND_COUNT = args.islands

    print("=" * 50)
    print("  Caribbean Pirates - Open World")
    print("=" * 50)
    print(f"World Seed: {GameConfig.WORLD_SEED}")
    print(f"Islands: {GameConfig.ISLAND_COUNT}")
    print()
    print("Controls:")
    print("  Arrow Keys - Steer ship")
    print("  W/S - Raise/Lower sails")
    print("  A/D - Fire left/right cannons")
    print("  Space - Full stop")
    print("  M - Toggle minimap")
    print("  P - Pause")
    print("  ESC - Quit")
    print()
    print("Starting game...")
    print("=" * 50)

    # Create and run game
    game = Game()
    game.initialize(GameConfig.WORLD_SEED)
    game.run()

if __name__ == '__main__':
    main()
