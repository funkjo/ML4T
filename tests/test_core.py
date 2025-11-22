"""Tests for core functionality"""

import pytest
from ml4t_package.core import hello_ml4t, MLStrategy


def test_hello_ml4t():
    """Test the hello function."""
    result = hello_ml4t()
    assert result == "Hello from ML4T!"


def test_mlstrategy_instantiation():
    """Test MLStrategy class can be instantiated."""
    strategy = MLStrategy("test_strategy")
    assert strategy.name == "test_strategy"


def test_mlstrategy_fit_not_implemented():
    """Test that fit raises NotImplementedError."""
    strategy = MLStrategy("test_strategy")
    with pytest.raises(NotImplementedError):
        strategy.fit(None, None)


def test_mlstrategy_predict_not_implemented():
    """Test that predict raises NotImplementedError."""
    strategy = MLStrategy("test_strategy")
    with pytest.raises(NotImplementedError):
        strategy.predict(None)
