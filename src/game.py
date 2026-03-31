import tkinter as tk
import time
import matplotlib.pyplot as plt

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

        # Score global
        self.score_p1 = 0
        self.score_p2 = 0
        self.draws = 0

        # Statistiques
        self.game_durations = []
        self.start_time = None

        # Tournoi
        self.tournament_mode = False
        self.tournament_best_of = 3
        self.rounds_to_win = 2
        self.tournament_score_p1 = 0
        self.tournament_score_p2 = 0

        self.create_mode_selection()
        self.window.mainloop()

    # ------------------------
    # Écran sélection mode
    # ------------------------
    def create_mode_selection(self):
        self.clear_window()

        label = tk.Label(self.window, text="Choisissez un mode", font=("Arial", 16))
        label.pack(pady=10)

        btn_ai = tk.Button(
            self.window,
            text="Jouer contre IA",
            command=self.start_vs_ai
        )
        btn_ai.pack(pady=5)

        btn_2p = tk.Button(
            self.window,
            text="2 Joueurs",
            command=self.start_2players
        )
        btn_2p.pack(pady=5)

        tournament_label = tk.Label(self.window, text="Mode tournoi", font=("Arial", 12))
        tournament_label.pack(pady=(15, 5))

        btn_tournament_3_ai = tk.Button(
            self.window,
            text="Tournoi Best of 3 vs IA",
            command=lambda: self.start_tournament("ai", 3)
        )
        btn_tournament_3_ai.pack(pady=3)

        btn_tournament_5_ai = tk.Button(
            self.window,
            text="Tournoi Best of 5 vs IA",
            command=lambda: self.start_tournament("ai", 5)
        )
        btn_tournament_5_ai.pack(pady=3)

        btn_tournament_3_2p = tk.Button(
            self.window,
            text="Tournoi Best of 3 - 2 Joueurs",
            command=lambda: self.start_tournament("2players", 3)
        )
        btn_tournament_3_2p.pack(pady=3)

        btn_tournament_5_2p = tk.Button(
            self.window,
            text="Tournoi Best of 5 - 2 Joueurs",
            command=lambda: self.start_tournament("2players", 5)
        )
        btn_tournament_5_2p.pack(pady=3)

    def start_vs_ai(self):
        self.mode = "ai"
        self.tournament_mode = False
        self.start_game()

    def start_2players(self):
        self.mode = "2players"
        self.tournament_mode = False
        self.start_game()

    def start_tournament(self, mode, best_of):
        self.mode = mode
        self.tournament_mode = True
        self.tournament_best_of = best_of
        self.rounds_to_win = best_of // 2 + 1
        self.tournament_score_p1 = 0
        self.tournament_score_p2 = 0
        self.start_game()

    # ------------------------
    # Démarrage jeu
    # ------------------------
    def start_game(self):
        self.clear_window()
        self.board = create_board()
        self.current_player = 1
        self.start_time = time.time()

        self.status_label = tk.Label(
            self.window,
            text="Tour Joueur 1 (X)",
            font=("Arial", 14)
        )
        self.status_label.grid(row=0, column=0, columnspan=3)

        self.score_label = tk.Label(
            self.window,
            text=(
                f"Score global - J1: {self.score_p1} | "
                f"J2: {self.score_p2} | "
                f"Égalités: {self.draws}"
            ),
            font=("Arial", 12)
        )
        self.score_label.grid(row=4, column=0, columnspan=3)

        tournament_text = "Mode normal"
        if self.tournament_mode:
            tournament_text = (
                f"Tournoi Best of {self.tournament_best_of} | "
                f"Manches J1: {self.tournament_score_p1} - "
                f"J2: {self.tournament_score_p2}"
            )

        self.tournament_label = tk.Label(
            self.window,
            text=tournament_text,
            font=("Arial", 11)
        )
        self.tournament_label.grid(row=5, column=0, columnspan=3)

        self.create_buttons()

    # ------------------------
    # Boutons plateau
    # ------------------------
    def create_buttons(self):
        for r in range(3):
            for c in range(3):
                btn = tk.Button(
                    self.window,
                    text=" ",
                    width=6,
                    height=3,
                    font=("Arial", 24),
                    command=lambda row=r, col=c: self.play_turn(row, col)
                )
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
            self.status_label.config(
                text=f"Tour Joueur {self.current_player} ({symbol})"
            )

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
        duration = time.time() - self.start_time
        self.game_durations.append(duration)

        if winner == 1:
            self.score_p1 += 1
            if self.tournament_mode:
                self.tournament_score_p1 += 1
            self.status_label.config(text="Joueur 1 gagne ! 🎉")

        elif winner == 2:
            self.score_p2 += 1
            if self.tournament_mode:
                self.tournament_score_p2 += 1
            self.status_label.config(text="Joueur 2 gagne ! 🎉")

        else:
            self.draws += 1
            self.status_label.config(text="Égalité !")

        self.update_score()
        self.update_tournament_label()

        for r in range(3):
            for c in range(3):
                self.buttons[r][c].config(state="disabled")

        if self.tournament_mode and self.check_tournament_winner():
            return

        replay_btn = tk.Button(
            self.window,
            text="Rejouer",
            command=self.start_game
        )
        replay_btn.grid(row=6, column=0, columnspan=3)

        menu_btn = tk.Button(
            self.window,
            text="Menu",
            command=self.create_mode_selection
        )
        menu_btn.grid(row=7, column=0, columnspan=3)

        stats_btn = tk.Button(
            self.window,
            text="Voir Statistiques",
            command=self.show_statistics
        )
        stats_btn.grid(row=8, column=0, columnspan=3)

    # ------------------------
    # Vérifier gagnant tournoi
    # ------------------------
    def check_tournament_winner(self):
        if self.tournament_score_p1 >= self.rounds_to_win:
            self.status_label.config(text="🏆 Joueur 1 remporte le tournoi !")
        elif self.tournament_score_p2 >= self.rounds_to_win:
            self.status_label.config(text="🏆 Joueur 2 remporte le tournoi !")
        else:
            return False

        next_tournament_btn = tk.Button(
            self.window,
            text="Nouveau tournoi",
            command=self.reset_tournament
        )
        next_tournament_btn.grid(row=6, column=0, columnspan=3)

        menu_btn = tk.Button(
            self.window,
            text="Menu",
            command=self.create_mode_selection
        )
        menu_btn.grid(row=7, column=0, columnspan=3)

        stats_btn = tk.Button(
            self.window,
            text="Voir Statistiques",
            command=self.show_statistics
        )
        stats_btn.grid(row=8, column=0, columnspan=3)

        return True

    # ------------------------
    # Reset tournoi
    # ------------------------
    def reset_tournament(self):
        self.tournament_score_p1 = 0
        self.tournament_score_p2 = 0
        self.start_game()

    # ------------------------
    # Mise à jour score
    # ------------------------
    def update_score(self):
        self.score_label.config(
            text=(
                f"Score global - J1: {self.score_p1} | "
                f"J2: {self.score_p2} | "
                f"Égalités: {self.draws}"
            )
        )

    # ------------------------
    # Mise à jour label tournoi
    # ------------------------
    def update_tournament_label(self):
        if self.tournament_mode:
            self.tournament_label.config(
                text=(
                    f"Tournoi Best of {self.tournament_best_of} | "
                    f"Manches J1: {self.tournament_score_p1} - "
                    f"J2: {self.tournament_score_p2}"
                )
            )
        else:
            self.tournament_label.config(text="Mode normal")

    # ------------------------
    # Statistiques matplotlib
    # ------------------------
    def show_statistics(self):
        total_games = self.score_p1 + self.score_p2 + self.draws

        if total_games == 0:
            return

        avg_duration = sum(self.game_durations) / len(self.game_durations)

        labels = ["Joueur 1", "Joueur 2", "Égalités"]
        values = [self.score_p1, self.score_p2, self.draws]

        plt.figure()
        plt.bar(labels, values)
        plt.title("Statistiques des parties")
        plt.ylabel("Nombre de parties")
        plt.figtext(
            0.5,
            -0.05,
            f"Durée moyenne d'une partie: {avg_duration:.2f} secondes",
            ha="center"
        )
        plt.show()

    # ------------------------
    # Nettoyage fenêtre
    # ------------------------
    def clear_window(self):
        for widget in self.window.winfo_children():
            widget.destroy()