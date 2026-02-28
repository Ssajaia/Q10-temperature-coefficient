# Kerkhof's Law — Physics Simulation

A real-time particle simulation built with Pygame that demonstrates the Q10 temperature coefficient (commonly attributed to Kerkhof), showing how chemical and biological reaction rates change with temperature.

## The Law

```
R(T) = R₀ · Q10^((T - T₀) / 10)
```

| Symbol | Meaning |
|--------|---------|
| `R(T)` | Reaction rate at temperature T |
| `R₀`   | Reference reaction rate at T₀ |
| `Q10`  | Temperature coefficient (default: 2.0) |
| `T₀`   | Reference temperature (default: 20°C) |
| `T`    | Current temperature |

Every **+10°C** doubles the reaction rate. Every **-10°C** halves it.

## Physics Modelled

- Particles move with speeds sampled from the **Maxwell–Boltzmann distribution** (v ∝ √T)
- Velocities are rescaled in real-time when temperature changes
- **Elastic collisions** between equal-mass particles
- On collision, a reaction fires with probability equal to `R(T)`
- Reactants (blue) convert to products (orange) on successful reaction
- Products slowly revert to reactants at a fixed background rate
- Grid-accelerated collision detection for performance

## Project Structure

```
kerkhofs_sim/
├── main.py          # Entry point — pygame loop and event handling
├── simulation.py    # Simulation class — state management and update logic
├── particle.py      # Particle class — movement, bouncing, rendering
├── physics.py       # Kerkhof rate, Maxwell–Boltzmann speed, elastic collision
├── collision.py     # Grid-accelerated broadphase collision detection
├── renderer.py      # All drawing — panel, graphs, slider, simulation box
└── constants.py     # All constants — colours, sizes, physics parameters
```

## Requirements

```
pygame
```

Install with:

```bash
pip install pygame
```

## Running

```bash
cd kerkhofs_sim
python main.py
```

## Controls

| Key / Action | Effect |
|---|---|
| `↑` / `↓` | Increase / decrease temperature by 1°C |
| `+` / `-` | Add / remove 10 particles |
| `R` | Reset simulation |
| `Q` / `Esc` | Quit |
| Drag slider | Set temperature directly |

## Parameters

All parameters are in `constants.py`:

| Parameter | Default | Description |
|-----------|---------|-------------|
| `T0` | 20.0°C | Reference temperature |
| `R0` | 0.12 | Base reaction probability per collision |
| `Q10` | 2.0 | Doubling coefficient |
| `T_MIN` | 0.0°C | Minimum temperature |
| `T_MAX` | 60.0°C | Maximum temperature |
| `N_PARTICLES` | 120 | Initial particle count |

## Background

The Q10 rule was formally described by **Jacobus van't Hoff** in the 1880s as part of his broader work on reaction kinetics. The "Kerkhof" attribution comes from **Lambertus Kerkhof**, a Dutch soil scientist who applied the principle to microbial respiration rates in soil ecology. Both names refer to the same underlying exponential relationship between temperature and reaction rate.
