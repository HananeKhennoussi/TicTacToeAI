import tkinter as tk
import numpy as np
from src.board import create_board, make_move, check_winner
from src.player import ai_move

class TicTacToe:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Tic-Tac-Toe IA")
        self.board = create_board()
        self.buttons = [[None for _ in range(3)] for _ in range(3)]
        self.player_human = 1
        self.player_ai = 2
        self.score_human = 0
        self.score_ai = 0
        self.status_label = tk.Label(self.window, text="Votre tour !", font=("Arial", 14))
        self.status_label.grid(row=0, column=0, columnspan=3)
        self.create_buttons()
        self.window.mainloop()

    def create_buttons(self):
        for r in range(3):
            for c in range(3):
                btn = tk.Button(self.window, text=" ", width=6, height=3,
                                font=("Arial", 24),
                                command=lambda row=r, col=c: self.human_turn(row, col))
                btn.grid(row=r+1, column=c)
                self.buttons[r][c] = btn

    def human_turn(self, row, col):
        if make_move(self.board, row, col, self.player_human):
            self.update_buttons()
            winner = check_winner(self.board)
            if winner != -1:
                self.end_game(winner)
                return
            self.status_label.config(text="IA joue...")
            self.window.update()
            self.ai_turn()

    def ai_turn(self):
        row, col = ai_move(self.board, self.player_ai)
        make_move(self.board, row, col, self.player_ai)
        self.update_buttons()
        winner = check_winner(self.board)
        if winner != -1:
            self.end_game(winner)
            return
        self.status_label.config(text="Votre tour !")

    def update_buttons(self):
        symbols = {0: " ", 1: "X", 2: "O"}
        for r in range(3):
            for c in range(3):
                self.buttons[r][c].config(text=symbols[self.board[r, c]])

    def end_game(self, winner):
        if winner == self.player_human:
            self.score_human += 1
            self.status_label.config(text="Vous avez gagné ! 🎉")
        elif winner == self.player_ai:
            self.score_ai += 1
            self.status_label.config(text="L'IA a gagné ! 😎")
        else:
            self.status_label.config(text="Égalité !")

        # Afficher score
        score_text = f"Score - Joueur: {self.score_human} | IA: {self.score_ai}"
        score_label = tk.Label(self.window, text=score_text, font=("Arial", 12))
        score_label.grid(row=4, column=0, columnspan=3)

        # Bouton rejouer
        replay_btn = tk.Button(self.window, text="Rejouer", command=self.reset_game)
        replay_btn.grid(row=5, column=0, columnspan=3)

    def reset_game(self):
        self.board = create_board()
        for r in range(3):
            for c in range(3):
                self.buttons[r][c].config(text=" ")
        self.status_label.config(text="Votre tour !")


