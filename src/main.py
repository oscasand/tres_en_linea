from flask import Flask, render_template, request, redirect, url_for
from game import Game
from interface import render_board, display_message

app = Flask(__name__)
game = Game()

@app.route('/')
def index():
    board_display = []
    # Convert 1D list to 2D list for display
    for i in range(0, 9, 3):
        board_display.append(game.board[i:i+3])
    return render_template('index.html', board=board_display)

@app.route('/move', methods=['POST'])
def move():
    position = int(request.form['position'])
    if game.make_move(position):
        winner = game.check_winner()
        if winner:
            return redirect(url_for('winner'))
        if game.is_board_full():
            return redirect(url_for('draw'))
    return redirect(url_for('index'))

@app.route('/winner')
def winner():
    winner = game.check_winner()
    return render_template('winner.html', winner=winner)

@app.route('/draw')
def draw():
    return render_template('draw.html')

if __name__ == '__main__':
    app.run(debug=True)