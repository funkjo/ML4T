"""
Basic usage example for ML4T package

This example demonstrates how to:
1. Use the hello_ml4t function
2. Create a custom ML trading strategy
3. Train and use the strategy with sample data
"""

import numpy as np
import pandas as pd
from ml4t_package import hello_ml4t, MLStrategy


# Example 1: Basic package usage
def example_hello():
    """Demonstrate basic package import and function call."""
    print("=" * 50)
    print("Example 1: Basic Package Usage")
    print("=" * 50)
    message = hello_ml4t()
    print(f"Message from package: {message}\n")


# Example 2: Create a simple moving average crossover strategy
class MovingAverageCrossoverStrategy(MLStrategy):
    """
    Simple moving average crossover strategy.

    Generates buy signals when short MA crosses above long MA,
    and sell signals when short MA crosses below long MA.
    """

    def __init__(self, name="MA_Crossover", short_window=20, long_window=50):
        super().__init__(name)
        self.short_window = short_window
        self.long_window = long_window
        self.short_ma = None
        self.long_ma = None

    def fit(self, X, y=None):
        """
        Calculate moving averages from training data.

        Args:
            X: DataFrame with 'close' column (price data)
            y: Not used for this strategy (optional)
        """
        print(f"Training {self.name} strategy...")
        print(f"Short window: {self.short_window}, Long window: {self.long_window}")

        # Calculate moving averages
        self.short_ma = X['close'].rolling(window=self.short_window).mean()
        self.long_ma = X['close'].rolling(window=self.long_window).mean()

        print(f"Strategy trained on {len(X)} data points\n")
        return self

    def predict(self, X):
        """
        Generate trading signals.

        Args:
            X: DataFrame with 'close' column (price data)

        Returns:
            Array of signals: 1 (buy), -1 (sell), 0 (hold)
        """
        short_ma = X['close'].rolling(window=self.short_window).mean()
        long_ma = X['close'].rolling(window=self.long_window).mean()

        # Generate signals
        signals = np.zeros(len(X))
        signals[short_ma > long_ma] = 1   # Buy signal
        signals[short_ma < long_ma] = -1  # Sell signal

        return signals


# Example 3: Use the custom strategy with sample data
def example_custom_strategy():
    """Demonstrate creating and using a custom strategy."""
    print("=" * 50)
    print("Example 2: Custom Moving Average Strategy")
    print("=" * 50)

    # Generate sample price data
    np.random.seed(42)
    dates = pd.date_range('2023-01-01', periods=200, freq='D')

    # Simulate price data with trend and noise
    trend = np.linspace(100, 150, 200)
    noise = np.random.normal(0, 5, 200)
    prices = trend + noise

    # Create DataFrame
    data = pd.DataFrame({
        'date': dates,
        'close': prices
    })
    data.set_index('date', inplace=True)

    print(f"Sample data shape: {data.shape}")
    print(f"Price range: ${data['close'].min():.2f} - ${data['close'].max():.2f}\n")

    # Create and train strategy
    strategy = MovingAverageCrossoverStrategy(
        name="MA_Crossover_20_50",
        short_window=20,
        long_window=50
    )

    # Fit the strategy
    strategy.fit(data)

    # Generate predictions
    signals = strategy.predict(data)

    # Add signals to dataframe
    data['signal'] = signals

    # Calculate signal statistics
    buy_signals = (signals == 1).sum()
    sell_signals = (signals == -1).sum()
    hold_signals = (signals == 0).sum()

    print("Signal Summary:")
    print(f"  Buy signals:  {buy_signals}")
    print(f"  Sell signals: {sell_signals}")
    print(f"  Hold signals: {hold_signals}")
    print(f"\nLast 10 signals:")
    print(data[['close', 'signal']].tail(10))
    print()


# Example 4: Create a machine learning based strategy
class MLRegressionStrategy(MLStrategy):
    """
    Strategy using scikit-learn for predictions.

    Uses simple features and linear regression to predict returns.
    """

    def __init__(self, name="ML_Regression"):
        super().__init__(name)
        self.model = None

    def _create_features(self, X):
        """Create simple technical features."""
        features = pd.DataFrame()
        features['returns'] = X['close'].pct_change()
        features['ma_5'] = X['close'].rolling(5).mean()
        features['ma_20'] = X['close'].rolling(20).mean()
        features['volatility'] = X['close'].rolling(10).std()
        return features.fillna(0)

    def fit(self, X, y):
        """
        Train the ML model.

        Args:
            X: DataFrame with 'close' column
            y: Target variable (e.g., future returns)
        """
        from sklearn.linear_model import LinearRegression

        print(f"Training {self.name} strategy with ML model...")

        features = self._create_features(X)

        # Remove NaN values
        valid_idx = ~(features.isna().any(axis=1) | pd.isna(y))
        X_train = features[valid_idx]
        y_train = y[valid_idx]

        self.model = LinearRegression()
        self.model.fit(X_train, y_train)

        print(f"Model trained on {len(X_train)} samples")
        print(f"Model score: {self.model.score(X_train, y_train):.4f}\n")
        return self

    def predict(self, X):
        """
        Generate predictions using the ML model.

        Returns:
            Array of predicted values
        """
        if self.model is None:
            raise ValueError("Model not trained. Call fit() first.")

        features = self._create_features(X)
        predictions = self.model.predict(features)

        # Convert to signals: positive prediction = buy, negative = sell
        signals = np.where(predictions > 0.001, 1,
                          np.where(predictions < -0.001, -1, 0))
        return signals


def example_ml_strategy():
    """Demonstrate ML-based strategy."""
    print("=" * 50)
    print("Example 3: Machine Learning Strategy")
    print("=" * 50)

    # Generate sample data
    np.random.seed(42)
    dates = pd.date_range('2023-01-01', periods=200, freq='D')

    trend = np.linspace(100, 150, 200)
    noise = np.random.normal(0, 5, 200)
    prices = trend + noise

    data = pd.DataFrame({
        'date': dates,
        'close': prices
    })
    data.set_index('date', inplace=True)

    # Create target variable (next day's return)
    data['future_return'] = data['close'].pct_change().shift(-1)

    # Split into train/test
    train_size = int(len(data) * 0.8)
    train_data = data[:train_size]
    test_data = data[train_size:]

    print(f"Training data: {len(train_data)} days")
    print(f"Testing data: {len(test_data)} days\n")

    # Create and train strategy
    strategy = MLRegressionStrategy(name="LinearRegression_Strategy")
    strategy.fit(train_data[['close']], train_data['future_return'])

    # Generate predictions on test data
    test_signals = strategy.predict(test_data[['close']])

    print("Test Set Signal Summary:")
    print(f"  Buy signals:  {(test_signals == 1).sum()}")
    print(f"  Sell signals: {(test_signals == -1).sum()}")
    print(f"  Hold signals: {(test_signals == 0).sum()}")
    print()


def main():
    """Run all examples."""
    print("\n" + "=" * 50)
    print("ML4T Package Usage Examples")
    print("=" * 50 + "\n")

    # Run examples
    example_hello()
    example_custom_strategy()
    example_ml_strategy()

    print("=" * 50)
    print("Examples completed!")
    print("=" * 50)


if __name__ == "__main__":
    main()
