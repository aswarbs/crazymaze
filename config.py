"""Configuration management for Crazymaze."""
import os
from dataclasses import dataclass
from typing import Dict, List
from pathlib import Path


@dataclass
class MazeConfig:
    """Maze generation configuration."""
    width: int = 20
    height: int = 20
    algorithms: List[str] = None
    default_algorithm: str = "prim"
    
    def __post_init__(self):
        if self.algorithms is None:
            self.algorithms = ["prim", "dfs", "kruskal"]


@dataclass
class UIConfig:
    """User interface configuration."""
    theme: str = "dark"
    cell_size: int = 30
    animation_speed: float = 0.1
    show_fps: bool = True
    fullscreen: bool = False


@dataclass
class LoggingConfig:
    """Logging configuration."""
    level: str = "INFO"
    log_dir: str = "logbank"
    format: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    enable_file_logging: bool = True


@dataclass
class Config:
    """Main application configuration."""
    maze: MazeConfig = None
    ui: UIConfig = None
    logging: LoggingConfig = None
    script_dir: str = "scriptbank/crazy_maze_scripts"
    data_dir: str = "databank"
    
    def __post_init__(self):
        if self.maze is None:
            self.maze = MazeConfig()
        if self.ui is None:
            self.ui = UIConfig()
        if self.logging is None:
            self.logging = LoggingConfig()
    
    @classmethod
    def from_env(cls) -> "Config":
        """Create config from environment variables."""
        return cls(
            maze=MazeConfig(
                width=int(os.getenv("MAZE_WIDTH", 20)),
                height=int(os.getenv("MAZE_HEIGHT", 20)),
                default_algorithm=os.getenv("MAZE_ALGORITHM", "prim")
            ),
            ui=UIConfig(
                theme=os.getenv("UI_THEME", "dark"),
                cell_size=int(os.getenv("CELL_SIZE", 30)),
                animation_speed=float(os.getenv("ANIMATION_SPEED", 0.1))
            )
        )


def get_config() -> Config:
    """Get the application configuration."""
    return Config.from_env()
