import streamlit as st
import random
import time
import numpy as np
from typing import List, Tuple

# Set page config
st.set_page_config(
    page_title="🐍 Snake Game",
    page_icon="🐍",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Game constants
GRID_SIZE = 15
CELL_SIZE = 30
DIRECTIONS = {
    'UP': (0, -1),
    'DOWN': (0, 1),
    'LEFT': (-1, 0),
    'RIGHT': (1, 0)
}

class SnakeGame:
    def __init__(self):
        self.grid_size = GRID_SIZE
        self.reset_game()
    
    def reset_game(self):
        """Reset the game to initial state"""
        # Snake starts in the middle
        start_x, start_y = self.grid_size // 2, self.grid_size // 2
        self.snake = [(start_x, start_y), (start_x - 1, start_y)]
        self.direction = 'RIGHT'
        self.food = self.generate_food()
        self.score = 0
        self.game_over = False
        self.game_won = False
    
    def generate_food(self) -> Tuple[int, int]:
        """Generate food at random position not occupied by snake"""
        while True:
            food_pos = (random.randint(0, self.grid_size - 1), 
                       random.randint(0, self.grid_size - 1))
            if food_pos not in self.snake:
                return food_pos
    
    def move_snake(self):
        """Move snake in current direction"""
        if self.game_over:
            return
        
        # Get current head position
        head_x, head_y = self.snake[0]
        
        # Calculate new head position
        dx, dy = DIRECTIONS[self.direction]
        new_head = (head_x + dx, head_y + dy)
        
        # Check wall collision
        if (new_head[0] < 0 or new_head[0] >= self.grid_size or
            new_head[1] < 0 or new_head[1] >= self.grid_size):
            self.game_over = True
            return
        
        # Check self collision
        if new_head in self.snake:
            self.game_over = True
            return
        
        # Add new head
        self.snake.insert(0, new_head)
        
        # Check if food eaten
        if new_head == self.food:
            self.score += 10
            self.food = self.generate_food()
            
            # Check if won (snake fills most of the board)
            if len(self.snake) >= (self.grid_size * self.grid_size) * 0.8:
                self.game_won = True
        else:
            # Remove tail if no food eaten
            self.snake.pop()
    
    def change_direction(self, new_direction: str):
        """Change snake direction (prevent 180-degree turns)"""
        opposite_directions = {
            'UP': 'DOWN',
            'DOWN': 'UP',
            'LEFT': 'RIGHT',
            'RIGHT': 'LEFT'
        }
        
        if new_direction != opposite_directions.get(self.direction):
            self.direction = new_direction

def create_game_board(game: SnakeGame) -> str:
    """Create HTML representation of the game board"""
    
    # Color scheme
    colors = {
        'background': '#2C3E50',
        'snake_head': '#E74C3C',
        'snake_body': '#27AE60',
        'food': '#F39C12',
        'empty': '#34495E',
        'border': '#1ABC9C'
    }
    
    html = f"""
    <style>
    .game-container {{
        display: flex;
        justify-content: center;
        align-items: center;
        padding: 20px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 15px;
        box-shadow: 0 8px 32px rgba(0,0,0,0.3);
    }}
    .game-board {{
        display: grid;
        grid-template-columns: repeat({GRID_SIZE}, {CELL_SIZE}px);
        grid-template-rows: repeat({GRID_SIZE}, {CELL_SIZE}px);
        gap: 2px;
        padding: 10px;
        background-color: {colors['border']};
        border-radius: 10px;
        box-shadow: inset 0 0 20px rgba(0,0,0,0.2);
    }}
    .cell {{
        width: {CELL_SIZE}px;
        height: {CELL_SIZE}px;
        border-radius: 4px;
        transition: all 0.1s ease;
        position: relative;
    }}
    .empty {{ background-color: {colors['empty']}; }}
    .snake-head {{ 
        background: linear-gradient(45deg, #FF6B6B, #FF8E8E);
        box-shadow: 0 0 10px rgba(231, 76, 60, 0.5);
        animation: pulse 1s infinite;
    }}
    .snake-body {{ 
        background: linear-gradient(45deg, {colors['snake_body']}, #2ECC71);
        box-shadow: 0 0 5px rgba(39, 174, 96, 0.3);
    }}
    .food {{ 
        background: radial-gradient(circle, #FFD700, {colors['food']});
        box-shadow: 0 0 15px rgba(243, 156, 18, 0.8);
        animation: glow 2s infinite;
    }}
    
    @keyframes pulse {{
        0%, 100% {{ transform: scale(1); }}
        50% {{ transform: scale(1.1); }}
    }}
    
    @keyframes glow {{
        0%, 100% {{ box-shadow: 0 0 15px rgba(243, 156, 18, 0.8); }}
        50% {{ box-shadow: 0 0 25px rgba(243, 156, 18, 1), 0 0 35px rgba(255, 215, 0, 0.8); }}
    }}
    
    .food::before {{
        content: '🍎';
        font-size: 20px;
        position: absolute;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
    }}
    
    .snake-head::before {{
        content: '👀';
        font-size: 16px;
        position: absolute;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
    }}
    </style>
    
    <div class="game-container">
        <div class="game-board">
    """
    
    # Create grid
    for y in range(GRID_SIZE):
        for x in range(GRID_SIZE):
            pos = (x, y)
            if pos == game.snake[0]:  # Head
                cell_class = "cell snake-head"
            elif pos in game.snake[1:]:  # Body
                cell_class = "cell snake-body"
            elif pos == game.food:  # Food
                cell_class = "cell food"
            else:  # Empty
                cell_class = "cell empty"
            
            html += f'<div class="{cell_class}"></div>'
    
    html += """
        </div>
    </div>
    """
    
    return html

def main():
    # Initialize session state
    if 'game' not in st.session_state:
        st.session_state.game = SnakeGame()
    
    if 'last_move_time' not in st.session_state:
        st.session_state.last_move_time = time.time()
    
    if 'game_speed' not in st.session_state:
        st.session_state.game_speed = 0.3  # seconds between moves
    
    # Header
    st.markdown("""
    <div style='text-align: center; padding: 20px;'>
        <h1 style='color: #2C3E50; font-size: 3em; margin-bottom: 0;'>
            🐍 SNAKE GAME 🐍
        </h1>
        <p style='color: #7F8C8D; font-size: 1.2em; margin-top: 5px;'>
            Eat the apples, grow your snake, and avoid hitting the walls or yourself!
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    game = st.session_state.game
    
    # Game info and controls
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col1:
        st.markdown(f"""
        <div style='background: linear-gradient(135deg, #FF6B6B, #FF8E8E); padding: 15px; border-radius: 10px; text-align: center; color: white; font-weight: bold; box-shadow: 0 4px 15px rgba(0,0,0,0.2);'>
            <h3 style='margin: 0; font-size: 1.5em;'>SCORE</h3>
            <p style='margin: 5px 0 0 0; font-size: 2em;'>{game.score}</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown(f"""
        <div style='background: linear-gradient(135deg, #4ECDC4, #44A08D); padding: 15px; border-radius: 10px; text-align: center; color: white; font-weight: bold; margin-top: 10px; box-shadow: 0 4px 15px rgba(0,0,0,0.2);'>
            <h3 style='margin: 0; font-size: 1.2em;'>LENGTH</h3>
            <p style='margin: 5px 0 0 0; font-size: 1.8em;'>{len(game.snake)}</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        # Speed control
        st.markdown("**Game Speed**")
        speed_options = {"Slow 🐌": 0.5, "Normal 🚶": 0.3, "Fast 🏃": 0.15, "Lightning ⚡": 0.08}
        selected_speed = st.selectbox(
            "Choose speed:",
            options=list(speed_options.keys()),
            index=1,
            key="speed_selector"
        )
        st.session_state.game_speed = speed_options[selected_speed]
        
        # Restart button
        if st.button("🔄 NEW GAME", key="restart", use_container_width=True):
            st.session_state.game = SnakeGame()
            st.rerun()
    
    # Direction controls
    with col2:
        st.markdown("**🎮 CONTROLS**")
        
        # Up button
        up_col1, up_col2, up_col3 = st.columns([1, 1, 1])
        with up_col2:
            if st.button("⬆️", key="up", use_container_width=True):
                game.change_direction('UP')
        
        # Left, Down, Right buttons
        left_col, down_col, right_col = st.columns([1, 1, 1])
        with left_col:
            if st.button("⬅️", key="left", use_container_width=True):
                game.change_direction('LEFT')
        with down_col:
            if st.button("⬇️", key="down", use_container_width=True):
                game.change_direction('DOWN')
        with right_col:
            if st.button("➡️", key="right", use_container_width=True):
                game.change_direction('RIGHT')
    
    # Game status messages
    if game.game_over:
        st.markdown("""
        <div style='background: linear-gradient(135deg, #FF416C, #FF4B2B); padding: 20px; border-radius: 15px; text-align: center; color: white; margin: 20px 0; box-shadow: 0 8px 25px rgba(0,0,0,0.3);'>
            <h2 style='margin: 0; font-size: 2.5em;'>💥 GAME OVER! 💥</h2>
            <p style='margin: 10px 0 0 0; font-size: 1.3em;'>Don't give up! Try again and beat your score!</p>
        </div>
        """, unsafe_allow_html=True)
    elif game.game_won:
        st.markdown("""
        <div style='background: linear-gradient(135deg, #00C9FF, #92FE9D); padding: 20px; border-radius: 15px; text-align: center; color: white; margin: 20px 0; box-shadow: 0 8px 25px rgba(0,0,0,0.3);'>
            <h2 style='margin: 0; font-size: 2.5em;'>🎉 YOU WON! 🎉</h2>
            <p style='margin: 10px 0 0 0; font-size: 1.3em;'>Amazing! You're a Snake Game master!</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Game board
    board_html = create_game_board(game)
    st.markdown(board_html, unsafe_allow_html=True)
    
    # Game instructions
    with st.expander("📖 How to Play", expanded=False):
        st.markdown("""
        **🎯 Objective:** Eat as many apples as possible to grow your snake!
        
        **🎮 Controls:**
        - Use the arrow buttons above to change direction
        - Or use your keyboard arrow keys (if supported by browser)
        
        **🐍 Rules:**
        - The snake moves automatically in the chosen direction
        - Eat apples (🍎) to grow and increase your score
        - Avoid hitting the walls or your own body
        - The game gets more challenging as your snake grows!
        
        **🏆 Scoring:**
        - Each apple = 10 points
        - Try to get the highest score possible!
        
        **💡 Tips:**
        - Plan your moves ahead
        - Don't trap yourself in corners
        - Use the walls to your advantage for sharp turns
        """)
    
    # Auto-move the snake
    if not game.game_over and not game.game_won:
        current_time = time.time()
        if current_time - st.session_state.last_move_time >= st.session_state.game_speed:
            game.move_snake()
            st.session_state.last_move_time = current_time
            st.rerun()
        else:
            # Small delay before next rerun to prevent excessive CPU usage
            time.sleep(0.05)
            st.rerun()

if __name__ == "__main__":
    main()