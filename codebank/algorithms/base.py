"""Base class for maze generation algorithms."""
from abc import ABC, abstractmethod
from typing import List, Tuple
import numpy as np


class MazeAlgorithm(ABC):
    """Abstract base class for maze generation algorithms."""
    
    def __init__(self, width: int, height: int):
        """Initialize the algorithm with maze dimensions.
        
        Args:
            width: Width of the maze
            height: Height of the maze
        """
        self.width = width
        self.height = height
        self.maze = np.ones((height, width), dtype=bool)
    
    @abstractmethod
    def generate(self) -> np.ndarray:
        """Generate the maze.
        
        Returns:
            2D numpy array representing the maze (True for walls, False for paths)
        """
        pass
    
    def get_maze(self) -> np.ndarray:
        """Get the generated maze.
        
        Returns:
            The maze as a 2D numpy array
        """
        return self.maze
    
    def validate_dimensions(self, width: int, height: int) -> bool:
        """Validate maze dimensions.
        
        Args:
            width: Maze width
            height: Maze height
        
        Returns:
            True if dimensions are valid
        """
        return 3 <= width <= 500 and 3 <= height <= 500
