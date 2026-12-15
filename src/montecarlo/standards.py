import numpy as np

class Normal:
    """A normal (Gaussian) distributed random variable."""

    def __init__(self, mean: float, std: float) -> None:
        """Initialize a normal distribution.

        Args:
            mean (float): Mean (center) of the distribution.
            std (float): Standard deviation of the distribution.
        """
        self.mean = mean
        self.std = std

    def sample(self, rng: np.random.Generator) -> float:
        """Draw a random sample from the normal distribution.

        Args:
            rng (np.random.Generator): NumPy random number generator.

        Returns:
            float: A randomly sampled value from N(mean, std).
        """
        return float(rng.normal(self.mean, self.std))


class Uniform:
    """A uniformly distributed random variable over the interval [low, high)."""
    def __init__(self, low: float, high: float) -> None:
        """Initialize a uniform distribution.

        Args:
            low (float): Lower boundary of the interval.
            high (float): Upper boundary of the interval.
        """

        self.low=low
        self.high=high

    def sample(self, rng: np.random.Generator) -> float:

        """Draw a random sample from the uniform distribution.

        Args:
            rng (np.random.Generator): NumPy random number generator.

        Returns:
            float: A randomly sampled value between low and high.
        """
        return rng.uniform(self.low,self.high)

class Poisson:

    """A Poisson distributed random variable with rate parameter lambda."""
    def __init__(self,lamda: float) -> None:

        """Initialize a Poisson distribution.

        Args:
            lamda (float): Expected rate of events (lambda), must be >= 0.
        """
        self.lamda = lamda

    def sample(self, rng:np.random.Generator) -> int:
        """Draw a random sample from the Poisson distribution.

        Args:
            rng (np.random.Generator): NumPy random number generator.

        Returns:
            int: A randomly sampled integer count.
        """
        return int(rng.poisson(self.lamda))
