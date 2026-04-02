import streamlit as st
import numpy as np

# Initialize board in session state
if "board" not in st.session_state:
    st.session_state.board = np.zeros((3, 3), dtype=int)
    st.session_state.current = 1
    st.session_state.game_over = False


def check_winner(b):
    if 3 in np.sum(b, axis=1) or 3 in np.sum(b, axis=0):
        return 'X'
    if -3 in np.sum(b, axis=1) or -3 in np.sum(b, axis=0):
        return 'O'
    if np.trace(b) == 3 or np.trace(np.fliplr(b)) == 3:
        return 'X'
    if np.trace(b) == -3 or np.trace(np.fliplr(b)) == -3:
        return 'O'
    if 0 not in b:
        return 'DRAW'
    return None


def make_move(row, col):
    if st.session_state.board[row, col] == 0 and not st.session_state.game_over:
        st.session_state.board[row, col] = st.session_state.current

        result = check_winner(st.session_state.board)

        if result:
            st.session_state.game_over = True
            if result == "DRAW":
                st.success("It's a Draw 🤝")
            else:
                st.success(f"{result} wins 🎉")
        else:
            st.session_state.current *= -1


def get_symbol(val):
    return "X" if val == 1 else "O" if val == -1 else ""


st.title("🎮 Tic Tac Toe")

# Show current player
if not st.session_state.game_over:
    player = "X" if st.session_state.current == 1 else "O"
    st.write(f"### Current Player: {player}")

# Create grid
for i in range(3):
    cols = st.columns(3)
    for j in range(3):
        with cols[j]:
            if st.button(get_symbol(st.session_state.board[i, j]), key=f"{i}-{j}"):
                make_move(i, j)

# Reset button
if st.button("🔄 Restart Game"):
    st.session_state.board = np.zeros((3, 3), dtype=int)
    st.session_state.current = 1
    st.session_state.game_over = False
