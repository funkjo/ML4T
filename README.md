# ML4T - Machine Learning for Trading

A Python package for developing and testing algorithmic trading strategies using machine learning.

## Project Structure

```
ML4T/
├── ml4t_package/           # Main package directory
│   ├── __init__.py
│   ├── core.py            # Core functionality
│   ├── tests/             # Unit tests
│   ├── examples/          # Usage examples
│   ├── docs/              # Documentation
│   ├── setup.py           # Package-specific setup
│   └── README.md          # Package documentation
├── basic_usage.py         # Example script using the package
└── setup.py               # Root setup for development
```

## Installation

### For Development (Recommended)

Install the package in editable mode from the root directory:

```bash
pip install -e .
```

This allows you to:
- Import the package from anywhere: `from ml4t_package.core import MLStrategy`
- Run the example script: `python basic_usage.py`
- Make changes to the package code and use them immediately

### Install Dependencies Only

```bash
pip install -r ml4t_package/requirements.txt
```

## Quick Start

### Running the Example

```bash
python basic_usage.py
```

This will demonstrate:
1. Basic package usage
2. Moving average crossover strategy
3. Machine learning-based strategy

### Using the Package in Your Code

```python
from ml4t_package.core import hello_ml4t, MLStrategy

# Test the package
print(hello_ml4t())

# Create a custom strategy
class MyStrategy(MLStrategy):
    def fit(self, X, y):
        # Your training logic
        pass

    def predict(self, X):
        # Your prediction logic
        pass
```

## Features

- Base classes for ML trading strategies
- Example implementations (Moving Average, ML Regression)
- Integration with scikit-learn, pandas, numpy
- Unit tests with pytest

## Running Tests

```bash
cd ml4t_package
pytest tests/
```

## Development

### Code Formatting
```bash
black ml4t_package/ basic_usage.py
```

### Linting
```bash
flake8 ml4t_package/
```

## License

MIT License - see [LICENSE](ml4t_package/LICENSE) for details
