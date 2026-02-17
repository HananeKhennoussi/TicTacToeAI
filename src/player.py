import numpy as np
import random
from src.board import check_winner

def ai_move(board, player, difficulty="hard"):
    """
    difficulty:
        - "easy"  -> joue aléatoirement parfois
        - "hard"  -> Minimax optimal
    """

    opponent = 1 if player == 2 else 2

    # ----------- MODE FACILE -----------
    if difficulty == "easy":
        # 50% de chance de jouer totalement aléatoire
        if random.random() < 0.5:
            empty_cells = [(r, c) for r in range(3) for c in range(3) if board[r, c] == 0]
            return random.choice(empty_cells)

    # ----------- MODE MINIMAX (HARD) -----------
    def minimax(b, depth, is_max):
        winner = check_winner(b)
        if winner == player:
            return 10 - depth
        elif winner == opponent:
            return depth - 10
        elif winner == 0:
            return 0

        if is_max:
            best = -np.inf
            for r in range(3):
                for c in range(3):
                    if b[r, c] == 0:
                        b[r, c] = player
                        score = minimax(b, depth + 1, False)
                        b[r, c] = 0
                        best = max(score, best)
            return best
        else:
            best = np.inf
            for r in range(3):
                for c in range(3):
                    if b[r, c] == 0:
                        b[r, c] = opponent
                        score = minimax(b, depth + 1, True)
                        b[r, c] = 0
                        best = min(score, best)
            return best

    best_score = -np.inf
    move = (0, 0)

    for r in range(3):
        for c in range(3):
            if board[r, c] == 0:
                board[r, c] = player
                score = minimax(board, 0, False)
                board[r, c] = 0
                if score > best_score:
                    best_score = score
                    move = (r, c)

    return move

