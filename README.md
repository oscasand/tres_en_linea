# Tic-Tac-Toe Game

This project is a simple implementation of the classic Tic-Tac-Toe game using Flask. It allows two players to play against each other in a web-based interface.

## Project Structure

# Tres en Línea (Tic-tac-toe)

This project is a simple implementation of the classic Tic-tac-toe game using Flask. It allows two players to play against each other in a web-based interface with automatic win/draw detection and a responsive design.

## Features

- Interactive web interface
- Automatic win detection
- Draw game detection
- Responsive design
- Play again functionality

## Project Structure

```
tres_en_linea/
├── src/
│   ├── __init__.py
│   ├── game.py          # Game logic
│   ├── interface.py     # Interface rendering
│   ├── main.py         # Flask application
│   └── templates/      # HTML templates
│       ├── index.html   # Game board
│       ├── winner.html  # Winner page
│       └── draw.html    # Draw game page
├── tests/
│   ├── __init__.py
│   └── test_game.py    # Game logic tests
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.x
- Flask

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/tres_en_linea.git
cd tres_en_linea
```

2. Create and activate a virtual environment:
```bash
python -m venv .venv
.venv\Scripts\activate  # On Windows
```

3. Install the required packages:
```bash
pip install -r requirements.txt
```

## Running the Game

1. Make sure your virtual environment is activated

2. Run the Flask application:
```bash
python src/main.py
```

3. Open your web browser and navigate to:
```
http://127.0.0.1:5000
```

## How to Play

1. The game starts with player X
2. Click on any empty square to make your move
3. Players alternate turns between X and O
4. The game automatically detects when a player wins or when there's a draw
5. Click "Play Again" to start a new game

## Components

### Game Logic (`game.py`)
The core game mechanics are implemented in the `Game` class, which handles:
- Game state management
- Player moves validation
- Win condition checking
- Draw detection

### Interface (`interface.py`)
Handles the rendering of game elements and message display

### Web Application (`main.py`)
The Flask application that:
- Routes game actions
- Manages game state
- Renders templates
- Handles player moves

## Development

To run the tests:
```bash
python -m pytest tests/
```

## License

This project is open source and available under the MIT License.