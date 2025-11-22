# Installation Guide for ML4T Package

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

## Installation Steps

### Option 1: Install Package in Development Mode (Recommended)

This is the best option for development, as it allows you to edit the code and use changes immediately.

```bash
# From the root directory (d:\funkj\Projects\ML4T)
pip install -e .
```

This will:
- Install the ml4t_package in editable mode
- Install all required dependencies (numpy, pandas, scikit-learn)
- Make the package importable from anywhere

### Option 2: Install Dependencies Only

If you just want to run the example without installing the package:

```bash
pip install -r requirements.txt
```

### Option 3: Install with Development Tools

For development with testing and code quality tools:

```bash
pip install -e ".[dev]"
```

This includes:
- pytest (testing)
- pytest-cov (coverage)
- black (code formatting)
- flake8 (linting)
- mypy (type checking)

## Verification

After installation, verify everything works:

### 1. Test the import
```bash
python -c "from ml4t_package.core import hello_ml4t; print(hello_ml4t())"
```

Expected output: `Hello from ML4T!`

### 2. Run the example script
```bash
python basic_usage.py
```

This should run all three examples and show trading signals.

### 3. Run the tests (if dev dependencies installed)
```bash
cd ml4t_package
pytest tests/
```

## Troubleshooting

### ModuleNotFoundError: No module named 'ml4t_package'

Make sure you're running from the root directory or have installed the package with `pip install -e .`

### ModuleNotFoundError: No module named 'numpy' (or pandas, sklearn)

Install the dependencies:
```bash
pip install -r requirements.txt
```

### Import works but basic_usage.py fails

Make sure you're in the root directory:
```bash
cd d:\funkj\Projects\ML4T
python basic_usage.py
```

## Project Structure After Installation

```
ML4T/
├── ml4t_package/           # The actual Python package
│   ├── __init__.py         # Makes it a package
│   ├── core.py            # Core functionality
│   ├── tests/             # Unit tests
│   └── examples/          # Additional examples
├── basic_usage.py         # Main example script
├── setup.py               # Installation configuration
├── requirements.txt       # Dependencies list
└── README.md             # Documentation
```

The package is designed so that:
- `basic_usage.py` at the root can import from `ml4t_package`
- You can run examples from the root directory
- The package can be installed and used in other projects
