# Caribbean Pirates - Open World Game

A procedurally generated open-world pirate game where you control a ship in the Caribbean.

![Game Type](https://img.shields.io/badge/Type-Open%20World-blue)
![Platform](https://img.shields.io/badge/Platform-Python%203.8%2B-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

## Features

- **Procedurally Generated World**: Every game creates a unique Caribbean map with 20+ islands
- **Realistic Ship Physics**: Wind-based sailing mechanics with realistic sailing angles
- **Naval Combat**: Broadside cannon combat with projectile physics
- **Trading System**: Buy and sell goods at port towns
- **Open World Exploration**: Discover islands, ports, and hidden locations
- **Dynamic Weather**: Wind patterns that affect sailing performance

## Game Systems

### World Generation
- Seed-based procedural generation for reproducible worlds
- Island generation with multiple biomes (tropical, volcanic, coral)
- Port towns with trading capabilities
- Resource distribution across islands

### Ship Control
- Wind-direction-based sailing (tacking mechanics)
- Variable sail control for speed management
- Ship health and damage system
- Ammunition and crew management

### Combat System
- Broadside cannon firing (left and right)
- Projectile physics with collision detection
- Ship damage affecting performance
- Enemy AI ships with patrol and combat behavior

### Economy
- Multiple tradeable goods (rum, sugar, wood, cannons, food, cloth)
- Dynamic pricing based on port specialization
- Starting gold: 1000
- Port-specific inventory systems

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd erotictaco
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

Or install packages individually:
```bash
pip install pygame numpy opensimplex
```

## Running the Game

### Basic Launch
```bash
python main.py
```

### Command Line Options

```bash
# Use a specific seed for world generation
python main.py --seed 12345

# Generate more or fewer islands
python main.py --islands 30

# Combine options
python main.py --seed 12345 --islands 25
```

## Controls

| Key | Action |
|-----|--------|
| **Arrow Keys** | Steer ship left/right |
| **W** | Raise sails (increase speed) |
| **S** | Lower sails (decrease speed) |
| **A** | Fire left cannons |
| **D** | Fire right cannons |
| **Space** | Full stop (drop all sails) |
| **M** | Toggle minimap |
| **P** | Pause game |
| **ESC** | Quit game |

## Gameplay Tips

1. **Sailing with the Wind**: Your ship moves fastest when sailing with the wind (wind at your back). Check the wind indicator in the HUD.

2. **Tacking**: When sailing against the wind, you'll move much slower. Angle your ship to catch the wind better.

3. **Combat**:
   - Position your ship broadside (perpendicular) to enemies
   - Fire when enemies are in range (indicated by proximity)
   - Watch your ammunition count

4. **Exploration**:
   - Discover islands to reveal them on your map
   - Look for ports (gray circles on islands) to trade
   - Larger islands may have more resources

5. **Trading**:
   - Each port has different prices for goods
   - Buy low, sell high at different ports
   - Check your gold in the top-right corner

## Project Structure

```
erotictaco/
├── main.py                 # Entry point
├── requirements.txt        # Dependencies
├── GAME_FRAMEWORK.md      # Detailed design document
├── src/
│   ├── core/              # Core game systems
│   │   ├── config.py      # Game configuration
│   │   ├── game.py        # Main game loop
│   │   └── renderer.py    # Rendering system
│   ├── world/             # World generation
│   │   ├── world_generator.py
│   │   └── island_generator.py
│   ├── entities/          # Game entities
│   │   └── ship.py        # Ship class with physics
│   ├── systems/           # Game systems
│   │   ├── combat.py      # Combat and projectiles
│   │   └── trading.py     # Economy and trading
│   ├── ui/                # User interface
│   │   ├── hud.py         # Heads-up display
│   │   └── camera.py      # Camera system
│   └── utils/             # Utilities
│       ├── math_utils.py  # Math helpers
│       └── noise.py       # Noise generation
```

## Architecture

The game is built with a modular architecture:

- **Game Loop**: 60 FPS update-render cycle
- **Entity-Component**: Ships are entities with physics, combat, and trading components
- **System Architecture**: Separate systems for combat, economy, rendering
- **Procedural Generation**: Noise-based terrain with configurable parameters

## Configuration

Edit `src/core/config.py` to customize:
- World size and island count
- Ship physics parameters
- Combat damage and ranges
- Economic starting values
- Visual settings

## Future Enhancements

See `GAME_FRAMEWORK.md` for the complete roadmap, including:
- Quest system with procedural missions
- Reputation and faction mechanics
- Advanced AI behaviors
- Weather effects (storms, fog)
- Ship upgrades and progression
- Multiple ship types
- Boarding mechanics
- Save/load system

## Development

### Adding New Features

The codebase is designed to be extensible:

1. **New Ship Types**: Extend `Ship` class in `src/entities/ship.py`
2. **New Game Systems**: Add to `src/systems/`
3. **UI Elements**: Add to `src/ui/`
4. **World Features**: Extend world generation in `src/world/`

### Debug Mode

Enable debug features by modifying `GameConfig` in `src/core/config.py`

## Performance

- Target: 60 FPS on modest hardware
- World size: 10,000 x 10,000 pixels
- Optimizations: Camera culling, only render visible elements

## Contributing

Contributions welcome! Areas of interest:
- Additional ship types
- Quest/mission system
- Enhanced AI behaviors
- Visual improvements
- Sound effects and music
- Save/load functionality

## License

MIT License - Feel free to use and modify for your projects

## Credits

Built with:
- **Pygame**: Game framework
- **NumPy**: Mathematical operations
- **OpenSimplex**: Procedural noise generation

## Troubleshooting

**Issue**: Game won't start
- Ensure Python 3.8+ is installed
- Verify all dependencies are installed: `pip install -r requirements.txt`

**Issue**: Low FPS
- Reduce island count: `python main.py --islands 10`
- Close other applications
- Check GameConfig.FPS setting

**Issue**: Ship not moving
- Check sail level (use W key to raise sails)
- Verify wind conditions in HUD
- Position ship to catch wind better

## Contact

For issues, questions, or suggestions, please open an issue on GitHub.

---

**Enjoy sailing the Caribbean seas! 🏴‍☠️⚓🌊**
