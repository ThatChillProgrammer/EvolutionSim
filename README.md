# EvolutionSim

EvolutionSim is a 2D artificial ecosystem simulation built with Python, Pygame, and NumPy. The project explores emergent behavior, population dynamics, predator-prey relationships, and eventually natural selection and machine learning.

Rather than scripting population outcomes, the simulation allows individual organisms to interact with their environment through local behavioral rules, resource consumption, reproduction, and survival.

## Project Status

Work in progress. The current development version focuses on establishing a functional, reproducible ecosystem before introducing genetic inheritance and intelligent agents.

## Current Features

- **Plants:** Growth, reproduction, limited lifespan, spatial seed dispersal, and population limits.
- **Herbivores:** Autonomous movement, food detection, consumption, hunger, aging, and reproduction.
- **Carnivores:** Hunting herbivores, consuming prey, and reproduction.
- **Raycasting-based perception:** Organisms scan their surroundings using directional rays and pixel-based detection.
- **Population dynamics:** Organism populations change according to resource availability, predation, reproduction, and mortality.
- **Object-oriented architecture:** Organism behavior is organized into classes with shared creature functionality.
- **Reproducible simulations:** Fixed simulation timesteps and seeded randomness support repeatable experiments.
- **Seed testing:** An experimental runner initializes fresh ecosystems using sequential seeds and tracks the longest survival time before either animal population becomes extinct.

Some of these features are in local development and may not yet be present in the published branch.

## Technologies

- Python
- Pygame — visualization, pixel-based perception, and simulation loop
- NumPy — numerical calculations and geometry

## Getting Started

Clone the repository:

```bash
git clone https://github.com/ThatChillProgrammer/EvolutionSim.git
cd EvolutionSim
```

Install dependencies:

```bash
python -m pip install pygame numpy
```

Run the simulation from the repository root:

```bash
python main.py
```

The simulation opens a 720 × 720 Pygame window. Initial population sizes and simulation parameters can be modified in `main.py`. Close the window to exit.

## Project Structure

```text
EvolutionSim/
├── classes/      # Organism classes and behavior
├── lib/          # Supporting project files
├── music/        # Audio assets
├── main.py       # Simulation entry point and ecosystem management
└── README.md
```

## Development Roadmap

- [x] Plant growth and reproduction
- [x] Autonomous herbivores
- [x] Directional environmental perception
- [x] Carnivore and predator-prey interactions
- [x] Fixed-timestep simulation
- [x] Basic automated seed testing
- [ ] CSV logging and population statistics
- [ ] Improve collision handling and simulation performance
- [ ] Headless simulation and parallel experiments
- [ ] Heritable organism attributes and genetic mutations
- [ ] Natural selection across generations
- [ ] Reinforcement learning for adaptive organism behavior
- [ ] Visualization of population trends and evolutionary changes

## Long-Term Goal

The goal is to develop an artificial ecosystem in which organisms adapt over successive generations through inherited traits, mutations, environmental pressures, and learned behavior. The simulation will provide a platform for experimenting with ecological stability, evolutionary processes, and autonomous decision-making.
