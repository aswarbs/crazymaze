"""Tests for utility functions."""
import pytest
from codebank.utils import (
    validate_maze_dimensions,
    PerformanceMonitor,
    ensure_directory_exists
)
from pathlib import Path
import tempfile


def test_validate_maze_dimensions():
    """Test maze dimension validation."""
    # Valid dimensions
    assert validate_maze_dimensions(5, 5) is True
    assert validate_maze_dimensions(20, 20) is True
    assert validate_maze_dimensions(500, 500) is True
    
    # Invalid dimensions
    assert validate_maze_dimensions(2, 2) is False
    assert validate_maze_dimensions(501, 501) is False
    assert validate_maze_dimensions(-5, 5) is False


def test_performance_monitor():
    """Test performance monitoring."""
    monitor = PerformanceMonitor()
    
    # Record some metrics
    monitor.record("generation_time", 1.0)
    monitor.record("generation_time", 2.0)
    monitor.record("generation_time", 3.0)
    
    # Check average
    avg = monitor.get_average("generation_time")
    assert avg == 2.0
    
    # Check summary
    summary = monitor.get_summary()
    assert "generation_time" in summary
    assert summary["generation_time"] == 2.0


def test_ensure_directory_exists():
    """Test directory creation utility."""
    with tempfile.TemporaryDirectory() as tmpdir:
        test_dir = Path(tmpdir) / "test" / "nested" / "dir"
        assert not test_dir.exists()
        
        result = ensure_directory_exists(str(test_dir))
        
        assert result.exists()
        assert result.is_dir()
