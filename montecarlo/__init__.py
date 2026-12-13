"""Monte Carlo integration of 2D functions over implicitly defined regions."""
from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("tscvki-montecarlo")
except PackageNotFoundError:  # running from a source tree that is not installed
    __version__ = "0+unknown"

from .montecarlo import MonteCarloIntegrator

__all__ = ["MonteCarloIntegrator", "__version__"]
