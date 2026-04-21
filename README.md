# Crazymaze

A Python-based maze generation and visualization tool that implements various maze generation algorithms.

## Overview

Crazymaze is an interactive project for generating, visualizing, and exploring mazes using different algorithmic approaches. The project is organized into modular components for easy extension and experimentation with maze generation algorithms.

## Project Structure

```
crazymaze/
├── crazymaze.py              # Main entry point
├── codebank/                 # Core implementation
│   ├── src_logic/            # Algorithm logic and controllers
│   ├── src_interface/        # UI and visualization
│   ├── src_scriptrunner/     # Script execution engine
│   └── logger/               # Logging utilities
├── scriptbank/               # Maze generation algorithm scripts
├── databank/                 # Data files and configurations
├── imagebank/                # Image assets and logos
└── logbank/                  # Runtime logs
```

## Features

- **Multiple Maze Generation Algorithms**: Implements various algorithms like Prim's algorithm
- **Interactive Visualization**: Visual representation of maze generation in real-time
- **Modular Architecture**: Easy to add new maze generation algorithms
- **Script-based Algorithm Runner**: Execute custom maze generation scripts
- **Logging System**: Comprehensive logging for debugging and analysis

## Getting Started

### Prerequisites

- Python 3.7 or higher
- Required Python libraries (see requirements below)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/aswarbs/crazymaze.git
cd crazymaze
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

### Usage

Run the main application:
```bash
python crazymaze.py
```

This will:
1. Scan the `scriptbank/crazy_maze_scripts` directory for available algorithms
2. Execute the Prim's maze generation algorithm on a 5x5 grid
3. Launch the interactive visualization interface

## Maze Generation Algorithms

Algorithms are stored as scripts in `scriptbank/crazy_maze_scripts/`. Current implementations include:

- **Prim's Algorithm** (`prim.py`): A randomized version of Prim's minimum spanning tree algorithm

## Project Components

### codebank/
- **src_logic**: Core maze generation and control logic
- **src_interface**: GUI and visualization components
- **src_scriptrunner**: Dynamic script discovery and execution
- **logger**: Centralized logging configuration

### Directory Bank Organization

- `scriptbank/`: Custom algorithm implementations
- `databank/`: Configuration files and data
- `imagebank/`: Logos and image assets
- `logbank/`: Runtime logs and debug information

## Architecture

The application follows a modular architecture:

1. **Script Scanner**: Discovers available maze algorithms
2. **Script Runner**: Executes algorithms with specified parameters
3. **Controller**: Manages the core logic and coordinates between components
4. **UI Controller**: Handles visualization and user interaction

## Contributing

Contributions are welcome! To add new maze generation algorithms:

1. Create a new Python script in `scriptbank/crazy_maze_scripts/`
2. Implement your maze generation algorithm
3. Test it with the script runner
4. Submit a pull request with documentation

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Contact

For questions or suggestions, please open an issue on the GitHub repository.

## Acknowledgments

- Based on classic maze generation algorithms from computer science
- Built with Python's modular architecture principles

---

**Happy Maze Generating! 🎲🔑**
