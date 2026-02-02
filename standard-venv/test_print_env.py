"""Tests for print_env module."""
import sys

from print_env import get_env_info


def test_get_env_info_returns_dict():
    """Test that get_env_info returns a dictionary."""
    result = get_env_info()
    assert isinstance(result, dict)


def test_get_env_info_has_executable():
    """Test that get_env_info includes executable path."""
    result = get_env_info()
    assert "executable" in result
    assert result["executable"] == sys.executable


def test_get_env_info_has_manager():
    """Test that get_env_info includes manager name."""
    result = get_env_info()
    assert "manager" in result
    assert "venv" in result["manager"]


def test_executable_is_string():
    """Test that executable is a string path."""
    result = get_env_info()
    assert isinstance(result["executable"], str)
    assert len(result["executable"]) > 0
