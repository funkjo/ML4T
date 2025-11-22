# Quick Start Guide

## Setup in 3 Steps

### 1. Install the package and dependencies

```bash
cd d:\funkj\Projects\ML4T
pip install -e .
```

This will install:
- The `ml4t_package` in development mode
- All dependencies (numpy, pandas, scikit-learn)

### 2. Run the example

```bash
python basic_usage.py
```

### 3. Start building your own strategies!

```python
from ml4t_package.core import MLStrategy

class MyStrategy(MLStrategy):
    def fit(self, X, y):
        # Your training code here
        pass

    def predict(self, X):
        # Your prediction code here
        return signals
```

## What You Get

### File Structure
```
ML4T/
├── basic_usage.py          ← Example script you can run immediately
├── ml4t_package/           ← The package with core functionality
│   ├── __init__.py
│   ├── core.py             ← MLStrategy base class
│   ├── tests/              ← Unit tests
│   └── examples/           ← More examples
```

### The Example Script Shows:

1. **Example 1**: Basic package usage
   - Simple function calls
   - Package import patterns

2. **Example 2**: Moving Average Crossover Strategy
   - Technical indicator-based strategy
   - Rule-based signal generation
   - Working with pandas DataFrames

3. **Example 3**: Machine Learning Strategy
   - Using scikit-learn models
   - Feature engineering
   - Train/test splits
   - Converting predictions to trading signals

## How It Works

The `basic_usage.py` file at the root can import from `ml4t_package` because:

1. Both are in the same root directory
2. Python can find `ml4t_package` as a package (it has `__init__.py`)
3. The import statement works: `from ml4t_package.core import MLStrategy`

## Next Steps

- **Read the code**: Open [basic_usage.py](basic_usage.py) to see examples
- **Customize**: Modify the example strategies or create your own
- **Test**: Run `pytest ml4t_package/tests/` to run unit tests
- **Extend**: Add new modules to `ml4t_package/` for additional features

## Common Commands

```bash
# Run the example
python basic_usage.py

# Install in development mode
pip install -e .

# Run tests
pytest ml4t_package/tests/

# Format code
black ml4t_package/ basic_usage.py

# Check code quality
flake8 ml4t_package/
```

## Need Help?

- See [INSTALL.md](INSTALL.md) for detailed installation instructions
- See [README.md](README.md) for complete documentation
- Check [ml4t_package/README.md](ml4t_package/README.md) for package details
