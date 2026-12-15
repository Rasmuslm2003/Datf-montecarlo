

from collections.abc import Callable
import numpy as np
from montecarlo.kinds import RandomInput


def propagate(rng: np.random.Generator,inputs: list[RandomInput],f: Callable[..., float],n: int = 10000,) -> np.ndarray:
    """Propagate uncertainties through a function using Monte Carlo simulation.

    Args:
        rng (np.random.Generator): NumPy random number generator instance.
        inputs (list[RandomInput]): A list of input objects providing a .sample(rng) method.
        f (Callable[..., float]): The model function that takes sampled inputs.
        n (int, optional): Number of Monte Carlo samples to draw. Defaults to 10000.

    Returns:
        np.ndarray: Array of simulated function outputs of length n.
    """

    samples=[]
    for item in inputs:
        values=[]
        for i in range(n):
            val=item.sample(rng)
            values.append(val)

        samples.append(np.array(values))
        
    result = f(*samples)
    return result
