"""Tests for configuration management."""
import pytest
from config import Config, MazeConfig, UIConfig, LoggingConfig


def test_default_config():
    """Test that default configuration is created correctly."""
    config = Config()
    assert config.maze.width == 20
    assert config.maze.height == 20
    assert config.ui.theme == "dark"
    assert config.logging.level == "INFO"


def test_maze_config():
    """Test maze configuration."""
    maze_config = MazeConfig(width=50, height=50)
    assert maze_config.width == 50
    assert maze_config.height == 50
    assert "prim" in maze_config.algorithms


def test_custom_config():
    """Test custom configuration."""
    config = Config(
        maze=MazeConfig(width=100, height=100),
        ui=UIConfig(theme="light")
    )
    assert config.maze.width == 100
    assert config.ui.theme == "light"
