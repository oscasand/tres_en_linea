def render_board(board):
    """Render the Tic-Tac-Toe board."""
    board_str = ""
    for row in board:
        board_str += " | ".join(row) + "\n"
        board_str += "-" * 9 + "\n"
    return board_str.strip()

def display_message(message):
    """Display a message to the user."""
    print(message)