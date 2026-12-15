# Monte Carlo Uncertainty Propagation Package

A modular, lightweight Python package for propagating uncertainties through arbitrary mathematical models and scientific functions using Monte Carlo simulations.

---

## Why this exists

In experimental physics and data science, estimating how measurement uncertainties propagate through complex non-linear functions can be analytically difficult or impossible. 

This package provides a simple framework to:
- Model arbitrary input distributions.
- Sample random variables using NumPy's random number generation.
- Propagate uncertainties through any user-defined function without rewriting package code.

---

## Installation

You can install this package directly into your active Python or conda environment using `pip` and Git:

# Clone the repository
git clone https://github.com/Rasmuslm2003/Datf-montecarlo.git

# Navigate into the project folder
cd Datf-montecarlo

# Install in editable mode
pip install -e .


## Main API
- **Blueprint**:
  - `RandomInput`: Base class specifying that any valid input must have a `.sample(rng)` method.

- **Input Types (`kinds.py`)**:
  - `Constant(value)`: An input that always returns the same fixed value.
  - `Empirical(data)`: Draws values randomly with replacement from an existing array of observations.
  - `Model(func)`: Wraps any custom function taking an `rng` and returning a sampled value.

- **Standard Distributions (`standards.py`)**:
  - `Normal(mean, std)`: A Gaussian distribution.
  - `Uniform(low, high)`: A uniformly distribution.
  - `Poisson(lamda)`: A Poisson distribution.

- **Propagation Function (`propagation.py`)**:
  - `propagate(rng, inputs, f, n=10000)`: Draws `n` samples from each input object in `inputs`, evaluates the function `f(*samples)`, and returns a NumPy array with the simulated results.


## Minimal Example

Example calculating the kinetic energy $E = \frac{1}{2} m v^2$, where mass $m$ is normally distributed and velocity $v$ is uniformly distributed:

import numpy as np
from montecarlo import Normal, Uniform, propagate

# 1. Create a random generator
rng = np.random.default_rng(seed=42)

# 2. Define the model function
def kinetic_energy(mass: float, velocity: float) -> float:
    return 0.5 * mass * velocity**2

# 3. Define inputs using the package classes
inputs = [
    Normal(mean=2.0, std=0.1),    # Mass: m ~ N(2.0, 0.1)
    Uniform(low=9.0, high=11.0),  # Velocity: v ~ U(9.0, 11.0)
]

# 4. Propagate uncertainties
energies = propagate(rng=rng, inputs=inputs, f=kinetic_energy, n=10000)

print(f"Mean Energy: {np.mean(energies):.2f} J")
print(f"Uncertainty: {np.std(energies):.2f} J")