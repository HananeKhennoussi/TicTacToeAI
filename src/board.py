import numpy as np

def create_board():
    """Créer un plateau 3x3 vide"""
    return np.zeros((3, 3), dtype=int)

def is_valid_move(board, row, col):
    """Vérifier si le coup est possible"""
    return board[row, col] == 0

def make_move(board, row, col, player):
    """Placer le pion si le coup est valide"""
    if is_valid_move(board, row, col):
        board[row, col] = player
        return True
    return False

def check_winner(board):
    """Vérifier s'il y a un gagnant ou égalité"""
    for player in [1, 2]:
        # lignes et colonnes
        if any(np.all(board[i, :] == player) for i in range(3)) or \
           any(np.all(board[:, i] == player) for i in range(3)):
            return player
        # diagonales
        if np.all(np.diag(board) == player) or np.all(np.diag(np.fliplr(board)) == player):
            return player
    # égalité
    if not np.any(board == 0):
        return 0
    return -1  # partie continue

