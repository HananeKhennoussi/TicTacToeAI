import time
import streamlit as st
import matplotlib.pyplot as plt

from src.board import create_board, make_move, check_winner
from src.player import ai_move


def init_session():
    if "board" not in st.session_state:
        st.session_state.board = create_board()

    if "mode" not in st.session_state:
        st.session_state.mode = "ai"

    if "difficulty" not in st.session_state:
        st.session_state.difficulty = "easy"

    if "current_player" not in st.session_state:
        st.session_state.current_player = 1

    if "score_p1" not in st.session_state:
        st.session_state.score_p1 = 0

    if "score_p2" not in st.session_state:
        st.session_state.score_p2 = 0

    if "draws" not in st.session_state:
        st.session_state.draws = 0

    if "game_over" not in st.session_state:
        st.session_state.game_over = False

    if "message" not in st.session_state:
        st.session_state.message = "Tour Joueur 1 (X)"

    if "start_time" not in st.session_state:
        st.session_state.start_time = time.time()

    if "durations" not in st.session_state:
        st.session_state.durations = []

    if "tournament_mode" not in st.session_state:
        st.session_state.tournament_mode = False

    if "best_of" not in st.session_state:
        st.session_state.best_of = 3

    if "tournament_score_p1" not in st.session_state:
        st.session_state.tournament_score_p1 = 0

    if "tournament_score_p2" not in st.session_state:
        st.session_state.tournament_score_p2 = 0


def reset_board():
    st.session_state.board = create_board()
    st.session_state.current_player = 1
    st.session_state.game_over = False
    st.session_state.message = "Tour Joueur 1 (X)"
    st.session_state.start_time = time.time()


def reset_tournament():
    st.session_state.tournament_score_p1 = 0
    st.session_state.tournament_score_p2 = 0
    reset_board()


def end_game(winner):
    duration = time.time() - st.session_state.start_time
    st.session_state.durations.append(duration)
    st.session_state.game_over = True

    if winner == 1:
        st.session_state.score_p1 += 1
        st.session_state.message = "Joueur 1 gagne ! 🎉"
        if st.session_state.tournament_mode:
            st.session_state.tournament_score_p1 += 1
    elif winner == 2:
        st.session_state.score_p2 += 1
        st.session_state.message = "Joueur 2 / IA gagne ! 🎉"
        if st.session_state.tournament_mode:
            st.session_state.tournament_score_p2 += 1
    else:
        st.session_state.draws += 1
        st.session_state.message = "Égalité !"


def handle_click(row, col):
    if st.session_state.game_over:
        return

    if not make_move(st.session_state.board, row, col, st.session_state.current_player):
        return

    winner = check_winner(st.session_state.board)
    if winner != -1:
        end_game(winner)
        return

    if st.session_state.mode == "ai":
        row_ai, col_ai = ai_move(
            st.session_state.board,
            2,
            st.session_state.difficulty
        )
        make_move(st.session_state.board, row_ai, col_ai, 2)

        winner = check_winner(st.session_state.board)
        if winner != -1:
            end_game(winner)
            return

    else:
        st.session_state.current_player = 2 if st.session_state.current_player == 1 else 1
        symbol = "X" if st.session_state.current_player == 1 else "O"
        st.session_state.message = f"Tour Joueur {st.session_state.current_player} ({symbol})"


def show_stats():
    total_games = (
        st.session_state.score_p1
        + st.session_state.score_p2
        + st.session_state.draws
    )

    if total_games == 0:
        st.info("Aucune statistique pour le moment.")
        return

    avg_duration = sum(st.session_state.durations) / len(st.session_state.durations)

    labels = ["Joueur 1", "Joueur 2 / IA", "Égalités"]
    values = [
        st.session_state.score_p1,
        st.session_state.score_p2,
        st.session_state.draws
    ]

    fig, ax = plt.subplots()
    ax.bar(labels, values)
    ax.set_title("Statistiques des parties")
    ax.set_ylabel("Nombre de parties")
    st.pyplot(fig)

    st.write(f"Durée moyenne d'une partie : **{avg_duration:.2f} secondes**")


st.set_page_config(page_title="Tic-Tac-Toe Streamlit", layout="centered")
st.title("🎮 Tic-Tac-Toe IA")

init_session()

st.sidebar.header("Configuration")
st.session_state.mode = st.sidebar.selectbox(
    "Mode de jeu",
    ["ai", "2players"],
    format_func=lambda x: "Jouer contre IA" if x == "ai" else "2 joueurs"
)

if st.session_state.mode == "ai":
    st.session_state.difficulty = st.sidebar.selectbox(
        "Difficulté IA",
        ["easy", "hard"],
        format_func=lambda x: "Facile" if x == "easy" else "Difficile"
    )

st.session_state.tournament_mode = st.sidebar.checkbox(
    "Mode tournoi",
    value=st.session_state.tournament_mode
)

if st.session_state.tournament_mode:
    st.session_state.best_of = st.sidebar.selectbox("Format tournoi", [3, 5, 7])

st.write(f"### {st.session_state.message}")
st.write(
    f"**Score global** — J1: {st.session_state.score_p1} | "
    f"J2/IA: {st.session_state.score_p2} | "
    f"Égalités: {st.session_state.draws}"
)

if st.session_state.tournament_mode:
    target = st.session_state.best_of // 2 + 1
    st.write(
        f"**Tournoi Best of {st.session_state.best_of}** — "
        f"J1: {st.session_state.tournament_score_p1} | "
        f"J2/IA: {st.session_state.tournament_score_p2} "
        f"(objectif: {target})"
    )

symbols = {0: " ", 1: "X", 2: "O"}

for r in range(3):
    cols = st.columns(3)
    for c in range(3):
        with cols[c]:
            st.button(
                symbols[st.session_state.board[r, c]],
                key=f"{r}-{c}",
                on_click=handle_click,
                args=(r, c),
                use_container_width=True
            )

if st.session_state.game_over and st.session_state.tournament_mode:
    target = st.session_state.best_of // 2 + 1
    if st.session_state.tournament_score_p1 >= target:
        st.success("🏆 Joueur 1 remporte le tournoi !")
    elif st.session_state.tournament_score_p2 >= target:
        st.success("🏆 Joueur 2 / IA remporte le tournoi !")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("Rejouer la manche"):
        reset_board()
        st.rerun()

with col2:
    if st.button("Nouveau tournoi"):
        reset_tournament()
        st.rerun()

with col3:
    if st.button("Voir statistiques"):
        show_stats()