"""Core functionality for ML4T package"""


def hello_ml4t():
    """Example function to demonstrate package structure."""
    return "Hello from ML4T!"


class MLStrategy:
    """Base class for machine learning trading strategies."""

    def __init__(self, name):
        self.name = name

    def fit(self, X, y):
        """Train the strategy on historical data."""
        raise NotImplementedError("Subclasses must implement fit method")

    def predict(self, X):
        """Generate trading signals."""
        raise NotImplementedError("Subclasses must implement predict method")
