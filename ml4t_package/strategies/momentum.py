"""Momentum based trading strategies"""

import numpy as np
import pandas as pd
from ..core import MLStrategy


class MomentumStrategy(MLStrategy):
    """
    Simple momentum strategy.

    Generates buy signals when price momentum is positive,
    and sell signals when momentum is negative.
    """

    def __init__(self, name="Momentum", lookback=10):
        super().__init__(name)
        self.lookback = lookback

    def fit(self, X, y=None):
        """Train the momentum strategy."""
        print(f"Training {self.name} strategy...")
        print(f"Lookback period: {self.lookback} days")
        print(f"Strategy trained on {len(X)} data points\n")
        return self

    def predict(self, X):
        """Generate trading signals based on momentum."""
        # Calculate momentum (rate of change)
        momentum = X['close'].pct_change(self.lookback)

        # Generate signals
        signals = np.zeros(len(X))
        signals[momentum > 0.02] = 1    # Buy signal (2% gain)
        signals[momentum < -0.02] = -1  # Sell signal (2% loss)

        return signals
