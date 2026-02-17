import tkinter as tk
from src.board import create_board, make_move, check_winner
from src.player import ai_move


class TicTacToe:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Tic-Tac-Toe")

        # Plateau
        self.board = create_board()
        self.buttons = [[None for _ in range(3)] for _ in range(3)]

        # Joueurs
        self.player1 = 1
        self.player2 = 2
        self.current_player = 1

        # Mode
        self.mode = None  # "ai" ou "2players"
        self.difficulty = "easy"

        # Score
        self.score_p1 = 0
        self.score_p2 = 0

        self.create_mode_selection()

        self.window.mainloop()

    # ------------------------
    # Écran sélection mode
    # ------------------------
    def create_mode_selection(self):
        self.clear_window()

        label = tk.Label(self.window, text="Choisissez un mode", font=("Arial", 16))
        label.pack(pady=10)

        btn_ai = tk.Button(self.window, text="Jouer contre IA",
                           command=self.start_vs_ai)
        btn_ai.pack(pady=5)

        btn_2p = tk.Button(self.window, text="2 Joueurs",
                           command=self.start_2players)
        btn_2p.pack(pady=5)

    def start_vs_ai(self):
        self.mode = "ai"
        self.start_game()

    def start_2players(self):
        self.mode = "2players"
        self.start_game()

    # ------------------------
    # Démarrage jeu
    # ------------------------
    def start_game(self):
        self.clear_window()
        self.board = create_board()
        self.current_player = 1

        self.status_label = tk.Label(self.window, text="Tour Joueur 1 (X)", font=("Arial", 14))
        self.status_label.grid(row=0, column=0, columnspan=3)

        self.score_label = tk.Label(self.window,
                                    text=f"Score - J1: {self.score_p1} | J2: {self.score_p2}",
                                    font=("Arial", 12))
        self.score_label.grid(row=4, column=0, columnspan=3)

        self.create_buttons()

    # ------------------------
    # Boutons plateau
    # ------------------------
    def create_buttons(self):
        for r in range(3):
            for c in range(3):
                btn = tk.Button(self.window,
                                text=" ",
                                width=6,
                                height=3,
                                font=("Arial", 24),
                                command=lambda row=r, col=c: self.play_turn(row, col))
                btn.grid(row=r + 1, column=c)
                self.buttons[r][c] = btn

    # ------------------------
    # Tour de jeu
    # ------------------------
    def play_turn(self, row, col):

        if not make_move(self.board, row, col, self.current_player):
            return

        self.update_buttons()

        winner = check_winner(self.board)
        if winner != -1:
            self.end_game(winner)
            return

        # Mode IA
        if self.mode == "ai" and self.current_player == 1:
            self.current_player = 2
            self.status_label.config(text="IA joue...")
            self.window.update()

            row_ai, col_ai = ai_move(self.board, 2, self.difficulty)
            make_move(self.board, row_ai, col_ai, 2)

            self.update_buttons()

            winner = check_winner(self.board)
            if winner != -1:
                self.end_game(winner)
                return

            self.current_player = 1
            self.status_label.config(text="Tour Joueur 1 (X)")

        else:
            # Mode 2 joueurs
            self.current_player = 2 if self.current_player == 1 else 1
            symbol = "X" if self.current_player == 1 else "O"
            self.status_label.config(text=f"Tour Joueur {self.current_player} ({symbol})")

    # ------------------------
    # Mise à jour visuelle
    # ------------------------
    def update_buttons(self):
        symbols = {0: " ", 1: "X", 2: "O"}
        for r in range(3):
            for c in range(3):
                self.buttons[r][c].config(text=symbols[self.board[r, c]])

    # ------------------------
    # Fin de partie
    # ------------------------
    def end_game(self, winner):

        if winner == 1:
            self.score_p1 += 1
            self.status_label.config(text="Joueur 1 gagne ! 🎉")
        elif winner == 2:
            self.score_p2 += 1
            self.status_label.config(text="Joueur 2 gagne ! 🎉")
        else:
            self.status_label.config(text="Égalité !")

        self.update_score()

        for r in range(3):
            for c in range(3):
                self.buttons[r][c].config(state="disabled")

        replay_btn = tk.Button(self.window,
                               text="Rejouer",
                               command=self.start_game)
        replay_btn.grid(row=5, column=0, columnspan=3)

        menu_btn = tk.Button(self.window,
                             text="Menu",
                             command=self.create_mode_selection)
        menu_btn.grid(row=6, column=0, columnspan=3)

    # ------------------------
    # Score
    # ------------------------
    def update_score(self):
        self.score_label.config(
            text=f"Score - J1: {self.score_p1} | J2: {self.score_p2}"
        )

    # ------------------------
    # Nettoyage fenêtre
    # ------------------------
    def clear_window(self):
        for widget in self.window.winfo_children():
            widget.destroy()

