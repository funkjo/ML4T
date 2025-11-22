# ML4T Package Examples

This directory contains usage examples for the ML4T package.

## Running the Examples

Make sure you have the package installed in development mode:

```bash
cd ml4t_package
pip install -e ".[dev]"
```

Then run the examples:

```bash
# Run the basic usage example
python examples/basic_usage.py
```

## Available Examples

### basic_usage.py

Comprehensive example demonstrating:

1. **Basic Package Usage**
   - Importing and using package functions
   - Simple hello world example

2. **Moving Average Crossover Strategy**
   - Creating a custom strategy class
   - Implementing technical indicator-based trading logic
   - Generating buy/sell signals

3. **Machine Learning Strategy**
   - Using scikit-learn with the ML4T framework
   - Feature engineering for trading
   - Training and testing a predictive model
   - Converting predictions to trading signals

## Example Output

When you run `basic_usage.py`, you'll see:
- Package initialization messages
- Training progress for each strategy
- Signal generation statistics
- Sample predictions on test data

## Extending the Examples

Feel free to modify these examples to:
- Add more technical indicators
- Try different ML models (Random Forest, XGBoost, etc.)
- Implement backtesting logic
- Add risk management rules
- Create visualization of signals and returns
