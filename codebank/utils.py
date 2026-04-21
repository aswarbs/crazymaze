"""Utility functions for Crazymaze."""
import os
import time
from functools import wraps
from pathlib import Path
from typing import Any, Callable, List


def timeit(func: Callable) -> Callable:
    """Decorator to measure function execution time."""
    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper


def ensure_directory_exists(path: str) -> Path:
    """Ensure a directory exists, creating it if necessary."""
    dir_path = Path(path)
    dir_path.mkdir(parents=True, exist_ok=True)
    return dir_path


def find_files(directory: str, extension: str = ".py") -> List[Path]:
    """Find all files with a given extension in a directory."""
    dir_path = Path(directory)
    if not dir_path.exists():
        return []
    return list(dir_path.glob(f"*{extension}"))


def validate_maze_dimensions(width: int, height: int) -> bool:
    """Validate maze dimensions."""
    return 3 <= width <= 500 and 3 <= height <= 500


class PerformanceMonitor:
    """Monitor performance metrics."""
    
    def __init__(self):
        self.metrics: dict = {}
    
    def record(self, key: str, value: float):
        """Record a metric."""
        if key not in self.metrics:
            self.metrics[key] = []
        self.metrics[key].append(value)
    
    def get_average(self, key: str) -> float:
        """Get the average of a metric."""
        if key not in self.metrics or not self.metrics[key]:
            return 0.0
        return sum(self.metrics[key]) / len(self.metrics[key])
    
    def clear(self):
        """Clear all metrics."""
        self.metrics.clear()
    
    def get_summary(self) -> dict:
        """Get a summary of all metrics."""
        return {key: self.get_average(key) for key in self.metrics}
