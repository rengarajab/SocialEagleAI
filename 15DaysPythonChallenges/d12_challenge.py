import streamlit as st
import random

# ---------------- Page Config ---------------- #
st.set_page_config(
    page_title="Tic-Tac-Toe ❌⭕",
    page_icon="🎮",
    layout="centered"
)

# ---------------- Custom CSS ---------------- #
st.markdown("""
<style>
    .stApp {background:#0E1117;color:#FAFAFA;}
    .main-header {font-size:3rem;font-weight:700;text-align:center;
        color:#FF4B4B;margin-bottom:1rem;text-shadow:2px 2px 4px rgba(0,0,0,0.5);}
    .status-container {text-align:center;margin:5px 0 15px;padding:10px;
        border-radius:10px;background:#262730;}
    .win-cell {background:#4CAF50 !important;animation:pulse 1s infinite;}
    @keyframes pulse {0%{transform:scale(1);}50%{transform:scale(1.05);}100%{transform:scale(1);}}
    .instructions {background:#262730;padding:15px;border-radius:10px;margin-top:20px;}
    .stButton>button {background:#FF4B4B;color:white;border:none;
        padding:10px 20px;border-radius:5px;font-weight:bold;transition:.3s;}
    .stButton>button:hover {background:#FF6B6B;transform:translateY(-2px);}
</style>
""", unsafe_allow_html=True)


# ---------------- Helpers ---------------- #
def initialize_game():
    """Init or reset state keys."""
    for k, v in {
        "board": [''] * 9,
        "current_player": "X",
        "game_over": False,
        "winner": None,
        "winning_line": [],
        "game_mode": "two_player",
    }.items():
        if k not in st.session_state:
            st.session_state[k] = v


def check_winner(board):
    lines = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]
    for line in lines:
        if board[line[0]] == board[line[1]] == board[line[2]] != "":
            return line
    return None


def check_draw(board):
    return all(cell != "" for cell in board) and not check_winner(board)


def computer_move():
    """Random move for O."""
    empty = [i for i, c in enumerate(st.session_state.board) if c == ""]
    if empty:
        mv = random.choice(empty)
        st.session_state.board[mv] = "O"
        st.session_state.current_player = "X"
        win = check_winner(st.session_state.board)
        if win:
            st.session_state.winner = "O"
            st.session_state.winning_line = win
            st.session_state.game_over = True
        elif check_draw(st.session_state.board):
            st.session_state.game_over = True


def make_move(idx):
    if st.session_state.game_over or st.session_state.board[idx] != "":
        return
    st.session_state.board[idx] = st.session_state.current_player
    win = check_winner(st.session_state.board)
    if win:
        st.session_state.winner = st.session_state.current_player
        st.session_state.winning_line = win
        st.session_state.game_over = True
    elif check_draw(st.session_state.board):
        st.session_state.game_over = True
    else:
        st.session_state.current_player = "O" if st.session_state.current_player == "X" else "X"
        if st.session_state.game_mode == "vs_computer" \
                and st.session_state.current_player == "O" \
                and not st.session_state.game_over:
            computer_move()


def reset_game():
    st.session_state.board = [''] * 9
    st.session_state.current_player = "X"
    st.session_state.game_over = False
    st.session_state.winner = None
    st.session_state.winning_line = []


# ---------------- Main App ---------------- #
def main():
    initialize_game()

    st.markdown('<h1 class="main-header">Tic-Tac-Toe ❌⭕</h1>', unsafe_allow_html=True)

    st.markdown("### Game Mode")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("👥 Two Players", use_container_width=True):
            st.session_state.game_mode = "two_player"
            reset_game()
            st.rerun()
    with c2:
        if st.button("🤖 VS Computer", use_container_width=True):
            st.session_state.game_mode = "vs_computer"
            reset_game()
            st.rerun()

    mode = "Two Players" if st.session_state.game_mode == "two_player" else "VS Computer"
    st.markdown(f"**Current Mode:** {mode}")
    st.markdown("---")

    # Status message
    if st.session_state.winner:
        st.markdown(f'<div class="status-container"><h2>🎉 Player '
                    f'{st.session_state.winner} Wins! 🎉</h2></div>',
                    unsafe_allow_html=True)
    elif st.session_state.game_over:
        st.markdown('<div class="status-container"><h2>🤝 Draw!</h2></div>',
                    unsafe_allow_html=True)
    else:
        icon = "❌" if st.session_state.current_player == "X" else "⭕"
        st.markdown(f'<div class="status-container"><h2>Current Player: {icon} '
                    f'{st.session_state.current_player}</h2></div>',
                    unsafe_allow_html=True)

    # -------- Game Board -------- #
    win_cells = st.session_state.winning_line or []
    rows = [st.columns(3) for _ in range(3)]
    for r in range(3):
        for c in range(3):
            idx = r * 3 + c
            label = st.session_state.board[idx] if st.session_state.board[idx] else " "
            cell_bg = "win-cell" if idx in win_cells else ""
            with rows[r][c]:
                st.button(
                    label,
                    key=f"cell_{idx}",
                    disabled=st.session_state.game_over
                             or (st.session_state.game_mode == "vs_computer"
                                 and st.session_state.current_player == "O"),
                    on_click=lambda i=idx: make_move(i),
                    help=f"Cell {idx}"
                )

    st.markdown("---")
    if st.button("🔄 Reset Game", use_container_width=True, type="primary"):
        reset_game()
        st.rerun()

    st.markdown("""
    <div class="instructions">
      <h3>🎮 How to Play</h3>
      <p>• Click an empty cell to place your mark.</p>
      <p>• Get 3 in a row (row, column, diagonal) to win.</p>
      <p>• Switch between Two Players or play the Computer.</p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
