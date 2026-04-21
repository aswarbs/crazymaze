"""Custom exceptions for Crazymaze."""


class CrazemazeException(Exception):
    """Base exception for all Crazymaze errors."""
    pass


class InvalidMazeConfigError(CrazemazeException):
    """Raised when maze configuration is invalid."""
    pass


class AlgorithmNotFoundError(CrazemazeException):
    """Raised when a requested algorithm is not found."""
    pass


class ScriptExecutionError(CrazemazeException):
    """Raised when script execution fails."""
    pass


class RenderingError(CrazemazeException):
    """Raised when rendering fails."""
    pass
