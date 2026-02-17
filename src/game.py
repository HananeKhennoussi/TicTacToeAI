from src.board import create_board, make_move, check_winner
from src.player import human_move, ai_move

def play_game():
    board = create_board()
    player_human = 1
    player_ai = 2
    turn = 1  # 1 = humain, 2 = IA

    print("Plateau initial :")
    print(board)

    while True:
        if turn == player_human:
            row, col = human_move(board)
            if make_move(board, row, col, player_human):
                turn = player_ai
        else:
            row, col = ai_move(board, player_ai)
            make_move(board, row, col, player_ai)
            turn = player_human

        print(board)
        winner = check_winner(board)
        if winner != -1:
            if winner == 0:
                print("Égalité !")
            elif winner == player_human:
                print("Vous avez gagné ! 🎉")
            else:
                print("L'IA a gagné ! 😎")
            break

if __name__ == "__main__":
    play_game()

