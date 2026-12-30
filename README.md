# EvolutionSim

EvolutionSim is a 2D artificial ecosystem simulation developed in Python using Pygame and NumPy. It explores emergent behavior, resource competition, predator–prey dynamics, population stability, and eventually evolution through genetic inheritance and natural selection.

Rather than prescribing population outcomes, the simulation allows individual organisms to interact through local rules governing movement, perception, hunger, reproduction, and mortality.

## Project Status

Active development. The current focus is establishing and understanding a reproducible ecosystem before introducing heritable traits and adaptive agents.

## Ecosystem Model

```mermaid
flowchart LR
    P[Plants] -->|Food| H[Herbivores]
    H -->|Prey| C[Carnivores]
    H -->|Consumption| PD[Plant mortality]
    C -->|Predation| HD[Herbivore mortality]
    P -->|Reproduction| P
    H -->|Reproduction| H
    C -->|Reproduction| C
```

- **Plants:** Growth, reproduction, limited lifespan, spatial seed dispersal, and population limits.
- **Herbivores:** Autonomous movement, food detection, consumption, hunger, aging, and reproduction.
- **Carnivores:** Autonomous hunting, prey consumption, and reproduction.
- **Environmental perception:** Directional raycasting and pixel-based detection.
- **Reproductive constraints:** Hunger, reproductive drive, mate proximity, and a recently implemented reproductive age restriction in the experimental version.
- **Simulation architecture:** Object-oriented organism classes, fixed simulation timesteps, seeded randomness, and automated epoch statistics.

## Experimental Results

### Experiment 01 — Reproductive Age Restriction

**Date:** December 29, 2026

The objective was to investigate ecosystem behavior after introducing an upper reproductive age limit. The restriction is intended to prevent indefinite reproduction by older organisms and introduce generational turnover.

The following results were recorded from five local simulation epochs. The experiment may differ from the currently published configuration in `main.py`.

| Experimental parameter | Value |
| --- | ---: |
| Initial plants | 55 |
| Initial herbivores | 55 |
| Initial carnivores | 7 |
| Plant population cap | 220 |
| Seeds | 0–4 |
| Epochs | 5 |
| Termination condition | First species extinction |

Reported survival times represent simulation time until the first extinction, not necessarily elapsed wall-clock time.

### Survival Statistics

| Metric | Result |
| --- | ---: |
| Mean survival time | 103 s |
| Median survival time | 89 s |
| Longest survival time | 165 s |
| Shortest survival time | 55 s |
| Best-performing seed | 2 |

```mermaid
xychart-beta
    title "Survival time by seed"
    x-axis ["Seed 0", "Seed 1", "Seed 2", "Seed 3", "Seed 4"]
    y-axis "Simulation time (seconds)" 0 --> 180
    bar [89, 144, 165, 62, 55]
```

### Population Statistics

Each population cell contains the peak and final count, respectively.

| Seed | Survival (s) | Plants (peak / final) | Herbivores (peak / final) | Carnivores (peak / final) | First extinction |
| ---: | ---: | ---: | ---: | ---: | --- |
| 0 | 89 | 220 / 203 | 84 / 5 | 17 / 0 | Carnivores |
| 1 | 144 | 220 / 220 | 65 / 6 | 20 / 0 | Carnivores |
| 2 | 165 | 220 / 0 | 192 / 191 | 14 / 3 | Plants |
| 3 | 62 | 220 / 0 | 141 / 137 | 14 / 9 | Plants |
| 4 | 55 | 220 / 0 | 175 / 173 | 14 / 10 | Plants |

### Peak Animal Populations

The first bar series represents herbivores; the second represents carnivores.

```mermaid
xychart-beta
    title "Peak animal populations"
    x-axis ["Seed 0", "Seed 1", "Seed 2", "Seed 3", "Seed 4"]
    y-axis "Population" 0 --> 220
    bar [84, 65, 192, 141, 175]
    bar [17, 20, 14, 14, 14]
```

### Extinction Distribution

```mermaid
pie showData
    title First species to become extinct
    "Plants" : 3
    "Carnivores" : 2
```

| Species | First extinctions | Frequency |
| --- | ---: | ---: |
| Plants | 3 | 60% |
| Herbivores | 0 | 0% |
| Carnivores | 2 | 40% |

Herbivores were never the first species to become extinct in these five trials. This does not imply that they would survive indefinitely if the simulation continued after the first extinction.

### Comparing Extinction Outcomes

| Metric | Carnivore extinction | Plant extinction |
| --- | ---: | ---: |
| Mean peak herbivores | 74.5 | 169.3 |
| Mean peak carnivores | 18.5 | 14.0 |
| Mean final herbivores | 5.5 | 167.0 |
| Mean survival time | 116.5 s | 94.0 s |

### Hypothesized Extinction Pathways

```mermaid
flowchart TD
    S[Initial ecosystem] --> A[Seeds 0–1]
    S --> B[Seeds 2–4]
    A --> C[Greater predator population growth]
    C --> D[Herbivore depletion]
    D --> E[Reduced prey availability]
    E --> F[Carnivore extinction]
    B --> G[Greater herbivore population growth]
    G --> H[Insufficient predator regulation]
    H --> I[Plant depletion]
    I --> J[Plant extinction]
    classDef plant fill:#d9f5dd,stroke:#238636,color:#153d20
    classDef predator fill:#ffe0e0,stroke:#b91c1c,color:#651515
    class F predator
    class J plant
```

These pathways are hypotheses inferred from peak and final population counts, not reconstructed time-series observations.

### Observations and Limitations

- All five trials reached the plant population cap of 220.
- Plant extinction occurred in trials with peak herbivore populations of 141–192 and reported peak carnivore populations of 14.
- Carnivore extinction occurred in trials with peak herbivore populations of 65–84 and peak carnivore populations of 17–20.
- The longest-running ecosystem survived 165 simulated seconds before plant extinction.
- Earlier exploratory trials with seeds 0 and 1 survived 49 and 52 seconds respectively. The latest trials survived 89 and 144 seconds, but initial populations and potentially other configuration parameters differed. This is not a controlled measurement of the age restriction's effect.
- Five trials are insufficient to establish long-term stability or general extinction probabilities. No trial maintained all three populations indefinitely.
- Peak counts do not reveal the timing of population changes or causes of death. Additionally, the published runner initializes some peak counters to hardcoded values; future experiments should initialize them from actual starting populations and verify that the random seed matches the reported seed.

### Next Experiment

Compare the same 50 seeds with and without the reproductive age restriction while holding all other parameters constant. Record population counts at regular intervals, births, deaths by cause, age distributions, reproductive eligibility, and hunger levels. Investigate whether the plant population cap or predator reproduction rate contributes to extinction risk.

## Technologies

- Python
- Pygame / pygame-ce — rendering, perception, and simulation loop
- NumPy — numerical calculations and geometry

## Getting Started

```bash
git clone https://github.com/ThatChillProgrammer/EvolutionSim.git
cd EvolutionSim
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pygame-ce numpy
python main.py
```

On Windows, activate the virtual environment with `.venv\Scripts\activate` instead. Run from the repository root so relative asset paths resolve correctly. Population sizes, map dimensions, and experiment settings can be modified in `main.py`. The experimental results above were recorded with Python 3.14.7 and pygame-ce 2.5.8.

## Project Structure

```text
EvolutionSim/
├── classes/       # Organism classes and behavior
├── lib/           # Supporting project files
├── music/         # Audio assets
├── main.py        # Simulation loop and experiment management
└── README.md      # Documentation and experimental results
```

## Development Roadmap

- [x] Plant growth and reproduction
- [x] Autonomous herbivores
- [x] Directional environmental perception
- [x] Carnivore and predator–prey interactions
- [x] Fixed-timestep simulation
- [x] Basic seed testing and population statistics
- [x] Reproductive age restriction (experimental version)
- [ ] Controlled multi-seed experiments
- [ ] CSV logging and population time-series visualization
- [ ] Death-cause and reproductive eligibility tracking
- [ ] Improve collision handling and simulation performance
- [ ] Headless simulation and parallel experiments
- [ ] Heritable organism attributes and genetic mutations
- [ ] Natural selection across generations
- [ ] Reinforcement learning for adaptive organism behavior

## Long-Term Goal

The goal is to develop an artificial ecosystem in which organisms adapt across generations through inherited traits, mutations, environmental pressures, and learned behavior. The project serves as a platform for investigating how complex ecological and evolutionary patterns emerge from simple individual rules.

## AI Usage Disclosure

All simulation source code, algorithms, organism behaviors, and implementation logic were written independently by the developer. No generative AI was used to write the project's source code.

Generative AI (ChatGPT) was used to assist with writing and organizing this README, analyzing developer-provided experimental results, discussing potential future experiments, and producing documentation diagrams. The simulation itself does not currently use generative AI or machine learning to control organisms.
