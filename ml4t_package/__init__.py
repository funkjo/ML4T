"""ML4T Package - Machine Learning for Trading"""

__version__ = "0.1.0"
__author__ = "Your Name"

# Import main classes/functions for convenient access
from .core import MLStrategy, hello_ml4t

# Define public API - what users should use
__all__ = [
    "MLStrategy",
    "hello_ml4t",
    "__version__",
]
