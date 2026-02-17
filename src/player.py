import numpy as np
from src.board import check_winner

def human_move(board):
    """Demande le coup au joueur humain"""
    while True:
        try:
            row = int(input("Choisis la ligne (0-2): "))
            col = int(input("Choisis la colonne (0-2): "))
            if 0 <= row <= 2 and 0 <= col <= 2:
                return row, col
            else:
                print("Indices hors limite !")
        except ValueError:
            print("Entrée invalide !")

def ai_move(board, player):
    """Choisit le meilleur coup pour l'IA avec Minimax"""
    opponent = 1 if player == 2 else 2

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

