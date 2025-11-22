"""Moving average based trading strategies"""

import numpy as np
import pandas as pd
from ..core import MLStrategy


class MovingAverageCrossover(MLStrategy):
    """
    Simple moving average crossover strategy.

    Generates buy signals when short MA crosses above long MA,
    and sell signals when short MA crosses below long MA.
    """

    def __init__(self, name="MA_Crossover", short_window=20, long_window=50):
        super().__init__(name)
        self.short_window = short_window
        self.long_window = long_window

    def fit(self, X, y=None):
        """Calculate moving averages from training data."""
        print(f"Training {self.name} strategy...")
        print(f"Short window: {self.short_window}, Long window: {self.long_window}")
        print(f"Strategy trained on {len(X)} data points\n")
        return self

    def predict(self, X):
        """Generate trading signals."""
        short_ma = X['close'].rolling(window=self.short_window).mean()
        long_ma = X['close'].rolling(window=self.long_window).mean()

        # Generate signals
        signals = np.zeros(len(X))
        signals[short_ma > long_ma] = 1   # Buy signal
        signals[short_ma < long_ma] = -1  # Sell signal

        return signals
