# Contributing to Crazymaze

Thank you for your interest in contributing! Here's how you can help improve the project.

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/yourusername/crazymaze.git`
3. Create a feature branch: `git checkout -b feature/your-feature-name`
4. Install development dependencies: `pip install -r requirements.txt`

## Development Workflow

### Setting Up Your Environment

```bash
# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Code Style

We use `black` and `flake8` for code formatting:

```bash
# Format code
black codebank tests

# Check code style
flake8 codebank tests
```

### Testing

Run the test suite:

```bash
pytest tests/ -v --cov=codebank
```

### Adding New Algorithms

1. Create a new file in `codebank/algorithms/`
2. Inherit from `MazeAlgorithm` base class
3. Implement the `generate()` method
4. Add tests in `tests/test_algorithms.py`

## Commit Guidelines

- Use clear, descriptive commit messages
- Reference issues when applicable: "Fixes #123"
- Keep commits focused on a single feature or fix

## Pull Request Process

1. Update the README if needed
2. Add tests for new functionality
3. Ensure all tests pass: `pytest`
4. Submit your PR with a clear description
5. Address any review feedback

## Reporting Issues

When reporting bugs, please include:

- Python version
- Operating system
- Steps to reproduce
- Expected vs actual behavior
- Error messages or logs

## Questions?

Feel free to open an issue or reach out via GitHub discussions.

Happy coding! 🎲
