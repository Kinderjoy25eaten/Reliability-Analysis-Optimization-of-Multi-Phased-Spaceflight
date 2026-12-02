
# Reliability Analysis and Optimization of Multi-Phased Spaceflight

A Python-based academic simulation and optimization framework for evaluating the reliability of phased-mission systems under mixed redundancy strategies.

The project investigates how hardware redundancy, component failures, maintenance and phase-transition shocks influence crew survival probability
 under system weight and cost constraints.

## Project Objectives

- Model component reliability using Continuous-Time Markov Chains (CTMCs).
- Evaluate mission outcomes using a graph-based representation of mission phases and rescue operations.
- Optimize hardware redundancy using discrete Particle Swarm Optimization (PSO).
- Compare non-repairable and repairable system reliability models.

## Mission Architecture

The simulated mission consists of four sequential operational phases and a rescue phase.

```text
Phase 1 → Phase 2 → Phase 3 → Phase 4 → Mission Success
   │         │         │         │
   └─────────┴─────────┴─────────┘
                  │ Failure
                  ▼
              Rescue Phase
               /       \
         Crew Saved   Total Loss
```

Each mission phase requires a specified set of component groups to remain operational at the phase boundary.

Crew survival probability includes both successful mission completion and successful rescue following mission failure.

## Mathematical Models

### 1. Baseline Model

The baseline model uses a non-repairable CTMC based on a pure-death process.

It incorporates:

- Hot and cold standby redundancy.
- Component failure rates.
- Continuous switching-system failures.
- On-demand switching failures.

### 2. Advanced Model

The advanced model extends the baseline by incorporating:

- State-dependent cascading failure rates.
- Phase-transition shock matrices.
- Continuous maintenance and repair.
- Birth-death Markov processes.

Component state probabilities are propagated using the matrix exponential:

$$P(t)=P(0)e^{Qt}$$

For active components in the advanced model:

$$Q_{net}=Q_{damage}+Q_{repair}$$

For inactive components, the model assumes repair-only dynamics:

$$Q_{net}=Q_{repair}$$

The mission probability evaluator uses mutually exclusive success and failure branches and conditions component distributions on preceding phase outcomes.

## Optimization

Discrete Particle Swarm Optimization searches for feasible redundancy configurations:

$$X=(n_H,n_C,n_o)$$

where:

- $n_H$: Additional hot standby units.
- $n_C$: Additional cold standby units.
- $n_o$: Additional online units.

The objective is to find a configuration with high crew survival probability subject to:

- Maximum system weight: 230 kg.
- Maximum system cost: 220 million cost units.

The default optimization uses 30 particles and 40 iterations with a fixed random seed for reproducibility.

## Repository Structure

```text
.
├── baseline_model.ipynb
├── advanced_model.ipynb
├── mission_probability.py
├── requirements.txt
└── README.md
```

- `baseline_model.ipynb`: Non-repairable reliability model and optimization.
- `advanced_model.ipynb`: Repairable reliability model with cascading failures and transition shocks.
- `mission_probability.py`: Shared recursive mission probability evaluator.
- `requirements.txt`: Python dependencies.

## Installation and Usage

Clone the repository:

```bash
git clone https://github.com/Kinderjoy25eaten/Reliability-Analysis-Optimization-of-Multi-Phased-Spaceflight.git
cd Reliability-Analysis-Optimization-of-Multi-Phased-Spaceflight
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Launch Jupyter Notebook:

```bash
jupyter notebook
```

Open and execute either notebook from top to bottom.

The notebooks report the best redundancy configuration found, crew survival probability, execution time, system weight, system cost and optimization convergence.

## Experimental Results

Both models were evaluated using 30 particles, 40 PSO iterations and a random seed of 42.

| Metric | Baseline Model | Advanced Model |
|---|---:|---:|
| Crew Survival Probability | 65.6733% | 85.2716% |
| System Weight | 225 kg | 230 kg |
| System Cost | 215 M | 213 M |
| Execution Time | 1.88 s | 1.61 s |

Both configurations satisfy the maximum weight constraint of 230 kg and cost constraint of 220 M.

The advanced model produces a modeled crew survival probability approximately 19.60 percentage points higher than the baseline under the specified simulation assumptions.

The baseline model allocates two additional cold standby units to component A, whereas the advanced model distributes them between components A and C.

Execution times are hardware-dependent. These results represent simulated outcomes rather than validated spacecraft reliability predictions.

## Model Assumptions and Limitations

- Component groups are assumed to be statistically independent.
- Mission success conditions are evaluated at phase boundaries.
- Rescue operations begin immediately after an unsuccessful mission phase.
- Hardware parameters represent illustrative simulation assumptions rather than validated spacecraft specifications.
- PSO is a heuristic optimization method and does not guarantee global optimality.
- Recursive enumeration of mission branches may become computationally expensive for larger mission graphs.
- - All phase durations and rate parameters use consistent abstract simulation time units.
- The current mission evaluator supports conjunction-based component survival requirements (AND logic).

## Technologies Used

Python, NumPy, SciPy, Matplotlib, Jupyter Notebook.

## Academic Context

Originally developed as an undergraduate optimization course project at the Indian Institute of Technology Guwahati. The implementation was subsequently revised to improve mission probability calculations and reproducibility.

This project is intended for academic exploration of reliability engineering, stochastic modeling and numerical optimization, not operational aerospace certification.
