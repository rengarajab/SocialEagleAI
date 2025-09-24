import streamlit as st
import random
import time

# ---------------------------
# Helper Functions
# ---------------------------

def init_session_state():
    """Initialize session state for game tracking."""
    if "user_score" not in st.session_state:
        st.session_state.user_score = 0
    if "computer_score" not in st.session_state:
        st.session_state.computer_score = 0
    if "total_games" not in st.session_state:
        st.session_state.total_games = 0
    if "game_history" not in st.session_state:
        st.session_state.game_history = []
    if "last_result" not in st.session_state:
        st.session_state.last_result = None
    if "streak" not in st.session_state:
        st.session_state.streak = 0
    if "best_streak" not in st.session_state:
        st.session_state.best_streak = 0
    if "show_countdown" not in st.session_state:
        st.session_state.show_countdown = False

def get_computer_choice():
    """Generate random computer choice."""
    return random.choice(['Rock', 'Paper', 'Scissors'])

def determine_winner(user_choice, computer_choice):
    """Determine the winner of the game."""
    if user_choice == computer_choice:
        return "Tie"
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        return "User"
    else:
        return "Computer"

def update_scores(result):
    """Update scores and streaks based on game result."""
    st.session_state.total_games += 1
    if result == "User":
        st.session_state.user_score += 1
        st.session_state.streak += 1
        if st.session_state.streak > st.session_state.best_streak:
            st.session_state.best_streak = st.session_state.streak
    elif result == "Computer":
        st.session_state.computer_score += 1
        st.session_state.streak = 0
    else:
        st.session_state.streak = 0

def get_choice_emoji(choice):
    """Return emoji for each choice."""
    emoji_map = {"Rock": "🪨", "Paper": "📄", "Scissors": "✂️"}
    return emoji_map.get(choice, "")

def get_celebration_message(streak):
    """Get celebration message based on streak."""
    if streak >= 10:
        return "🔥 LEGENDARY STREAK! 🔥"
    elif streak >= 7:
        return "⚡ INCREDIBLE! ⚡"
    elif streak >= 5:
        return "🌟 AMAZING STREAK! 🌟"
    elif streak >= 3:
        return "🎉 ON FIRE! 🎉"
    else:
        return ""

def reset_game():
    """Reset all game statistics."""
    st.session_state.user_score = 0
    st.session_state.computer_score = 0
    st.session_state.total_games = 0
    st.session_state.game_history = []
    st.session_state.last_result = None
    st.session_state.streak = 0
    st.session_state.best_streak = 0

# ---------------------------
# Streamlit App Configuration
# ---------------------------

st.set_page_config(
    page_title="Rock Paper Scissors Battle",
    page_icon="🎮",
    layout="centered"
)

# ---------------------------
# Enhanced Interactive Styles
# ---------------------------

st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Press+Start+2P:wght@400&display=swap');
        
        /* Main background with animated gradient */
        .stApp {
            background: linear-gradient(-45deg, #ee7752, #e73c7e, #23a6d5, #23d5ab);
            background-size: 400% 400%;
            animation: gradientShift 15s ease infinite;
        }
        
        @keyframes gradientShift {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }
        
        /* Gaming style title */
        .game-title {
            text-align: center;
            font-family: 'Press Start 2P', cursive;
            color: #fff;
            font-size: 2.5rem;
            margin-bottom: 2rem;
            text-shadow: 4px 4px 0px #000, 8px 8px 20px rgba(0,0,0,0.5);
            animation: pulse 2s ease-in-out infinite alternate;
        }
        
        @keyframes pulse {
            from { text-shadow: 4px 4px 0px #000, 8px 8px 20px rgba(255,0,0,0.5); }
            to { text-shadow: 4px 4px 0px #000, 8px 8px 20px rgba(0,255,255,0.5); }
        }
        
        /* Interactive score cards with hover effects */
        .score-card {
            background: rgba(255, 255, 255, 0.15);
            border-radius: 20px;
            padding: 1.5rem;
            text-align: center;
            color: white;
            font-weight: bold;
            backdrop-filter: blur(15px);
            border: 2px solid rgba(255, 255, 255, 0.3);
            transition: all 0.3s ease;
            cursor: pointer;
        }
        
        .score-card:hover {
            transform: translateY(-5px) scale(1.05);
            box-shadow: 0 15px 35px rgba(0,0,0,0.3);
            border-color: rgba(255, 255, 255, 0.6);
        }
        
        /* Animated choice buttons */
        .stButton button {
            width: 100%;
            height: 100px;
            font-size: 2rem;
            font-weight: bold;
            border-radius: 25px;
            border: 3px solid rgba(255, 255, 255, 0.3);
            background: rgba(255, 255, 255, 0.2);
            color: white;
            transition: all 0.3s ease;
            position: relative;
            overflow: hidden;
        }
        
        .stButton button:hover {
            background: rgba(255, 255, 255, 0.4);
            transform: translateY(-8px) scale(1.1);
            box-shadow: 0 20px 40px rgba(0,0,0,0.3);
            border-color: #fff;
        }
        
        .stButton button:active {
            transform: translateY(-4px) scale(1.05);
            animation: buttonPress 0.3s ease;
        }
        
        @keyframes buttonPress {
            0% { transform: scale(1.1); }
            50% { transform: scale(0.95); }
            100% { transform: scale(1.05); }
        }
        
        /* Epic battle result container */
        .battle-result {
            background: linear-gradient(135deg, rgba(255,215,0,0.3) 0%, rgba(255,69,0,0.3) 100%);
            border-radius: 25px;
            padding: 2rem;
            text-align: center;
            margin: 2rem 0;
            backdrop-filter: blur(20px);
            border: 3px solid rgba(255,215,0,0.5);
            animation: resultAppear 0.8s ease-out;
        }
        
        @keyframes resultAppear {
            0% { opacity: 0; transform: scale(0.3) rotateY(180deg); }
            50% { opacity: 0.7; transform: scale(1.1) rotateY(90deg); }
            100% { opacity: 1; transform: scale(1) rotateY(0deg); }
        }
        
        /* Celebration effects */
        .celebration {
            font-size: 3rem;
            animation: celebrate 1s ease-in-out infinite;
        }
        
        @keyframes celebrate {
            0%, 100% { transform: scale(1) rotate(0deg); }
            25% { transform: scale(1.2) rotate(-5deg); }
            75% { transform: scale(1.2) rotate(5deg); }
        }
        
        /* Streak indicator */
        .streak-indicator {
            background: linear-gradient(45deg, #ff6b6b, #feca57);
            border-radius: 50px;
            padding: 10px 20px;
            color: white;
            font-weight: bold;
            text-align: center;
            margin: 1rem 0;
            animation: streakGlow 2s ease-in-out infinite alternate;
        }
        
        @keyframes streakGlow {
            from { box-shadow: 0 0 5px rgba(255,107,107,0.5); }
            to { box-shadow: 0 0 20px rgba(254,202,87,0.8), 0 0 30px rgba(255,107,107,0.5); }
        }
        
        /* History items with slide-in animation */
        .history-item {
            background: rgba(255, 255, 255, 0.15);
            border-radius: 15px;
            padding: 1rem;
            margin: 0.5rem 0;
            color: white;
            backdrop-filter: blur(10px);
            border-left: 4px solid #00ff88;
            animation: slideIn 0.5s ease-out;
        }
        
        @keyframes slideIn {
            from { opacity: 0; transform: translateX(-100px); }
            to { opacity: 1; transform: translateX(0); }
        }
        
        /* Countdown animation */
        .countdown {
            font-size: 4rem;
            color: #fff;
            text-align: center;
            font-family: 'Press Start 2P', cursive;
            animation: countdownPulse 1s ease-in-out;
        }
        
        @keyframes countdownPulse {
            0% { transform: scale(2); opacity: 0; }
            50% { transform: scale(1.5); opacity: 1; }
            100% { transform: scale(1); opacity: 1; }
        }
        
        /* Floating particles effect */
        .floating-emoji {
            position: fixed;
            font-size: 2rem;
            animation: float 6s ease-in-out infinite;
            pointer-events: none;
            z-index: 1000;
        }
        
        @keyframes float {
            0% { transform: translateY(100vh) rotate(0deg); opacity: 1; }
            100% { transform: translateY(-100px) rotate(360deg); opacity: 0; }
        }
    </style>
""", unsafe_allow_html=True)

# ---------------------------
# Enhanced Interactive App
# ---------------------------

init_session_state()

# Epic Gaming Title with Animation
st.markdown('<h1 class="game-title">🎮 ROCK PAPER SCISSORS BATTLE 🎮</h1>', unsafe_allow_html=True)

# Add floating celebration particles for wins
if st.session_state.last_result and st.session_state.last_result["result"] == "User":
    st.markdown("""
        <div class="floating-emoji" style="left: 10%; animation-delay: 0s;">🎉</div>
        <div class="floating-emoji" style="left: 20%; animation-delay: 0.5s;">⭐</div>
        <div class="floating-emoji" style="left: 80%; animation-delay: 1s;">🏆</div>
        <div class="floating-emoji" style="left: 90%; animation-delay: 1.5s;">✨</div>
    """, unsafe_allow_html=True)

# Interactive Score Display with Hover Effects
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f'''
        <div class="score-card">
            <h4>YOUR WINS</h4>
            <h1 style="color: #00ff88;">{st.session_state.user_score}</h1>
        </div>
    ''', unsafe_allow_html=True)

with col2:
    st.markdown(f'''
        <div class="score-card">
            <h4>BATTLES</h4>
            <h1 style="color: #ffeb3b;">{st.session_state.total_games}</h1>
        </div>
    ''', unsafe_allow_html=True)

with col3:
    st.markdown(f'''
        <div class="score-card">
            <h4>CPU WINS</h4>
            <h1 style="color: #ff4757;">{st.session_state.computer_score}</h1>
        </div>
    ''', unsafe_allow_html=True)

with col4:
    st.markdown(f'''
        <div class="score-card">
            <h4>BEST STREAK</h4>
            <h1 style="color: #ffa502;">{st.session_state.best_streak}</h1>
        </div>
    ''', unsafe_allow_html=True)

# Current Streak Indicator
if st.session_state.streak > 0:
    celebration = get_celebration_message(st.session_state.streak)
    st.markdown(f'''
        <div class="streak-indicator">
            <div class="celebration">{celebration}</div>
            WIN STREAK: {st.session_state.streak}
        </div>
    ''', unsafe_allow_html=True)

st.markdown("---")

# Battle Arena - Enhanced Choice Buttons
st.markdown("### ⚔️ CHOOSE YOUR WEAPON ⚔️")

col1, col2, col3 = st.columns(3)

# Rock Button with special effects
with col1:
    if st.button("🪨\nROCK\nCRUSHER", key="rock"):
        # Show countdown effect
        countdown_placeholder = st.empty()
        for i in range(3, 0, -1):
            countdown_placeholder.markdown(f'<div class="countdown">{i}</div>', unsafe_allow_html=True)
            time.sleep(0.3)
        countdown_placeholder.markdown('<div class="countdown">BATTLE!</div>', unsafe_allow_html=True)
        time.sleep(0.5)
        countdown_placeholder.empty()
        
        computer_choice = get_computer_choice()
        result = determine_winner("Rock", computer_choice)
        update_scores(result)
        st.session_state.last_result = {
            "user": "Rock",
            "computer": computer_choice,
            "result": result
        }
        st.session_state.game_history.append(st.session_state.last_result)
        st.rerun()

# Paper Button
with col2:
    if st.button("📄\nPAPER\nWRAP", key="paper"):
        countdown_placeholder = st.empty()
        for i in range(3, 0, -1):
            countdown_placeholder.markdown(f'<div class="countdown">{i}</div>', unsafe_allow_html=True)
            time.sleep(0.3)
        countdown_placeholder.markdown('<div class="countdown">BATTLE!</div>', unsafe_allow_html=True)
        time.sleep(0.5)
        countdown_placeholder.empty()
        
        computer_choice = get_computer_choice()
        result = determine_winner("Paper", computer_choice)
        update_scores(result)
        st.session_state.last_result = {
            "user": "Paper",
            "computer": computer_choice,
            "result": result
        }
        st.session_state.game_history.append(st.session_state.last_result)
        st.rerun()

# Scissors Button
with col3:
    if st.button("✂️\nSCISSORS\nCUT", key="scissors"):
        countdown_placeholder = st.empty()
        for i in range(3, 0, -1):
            countdown_placeholder.markdown(f'<div class="countdown">{i}</div>', unsafe_allow_html=True)
            time.sleep(0.3)
        countdown_placeholder.markdown('<div class="countdown">BATTLE!</div>', unsafe_allow_html=True)
        time.sleep(0.5)
        countdown_placeholder.empty()
        
        computer_choice = get_computer_choice()
        result = determine_winner("Scissors", computer_choice)
        update_scores(result)
        st.session_state.last_result = {
            "user": "Scissors",
            "computer": computer_choice,
            "result": result
        }
        st.session_state.game_history.append(st.session_state.last_result)
        st.rerun()

# Epic Battle Results Display
if st.session_state.last_result:
    result_data = st.session_state.last_result
    
    # Enhanced result messages with more personality
    if result_data["result"] == "User":
        messages = [
            "💥 CRITICAL HIT! YOU DOMINATE! 💥",
            "⚡ LEGENDARY VICTORY! ⚡",
            "🔥 FLAWLESS VICTORY! 🔥",
            "🏆 CHAMPION MOVE! 🏆",
            "✨ PERFECTLY EXECUTED! ✨"
        ]
        result_message = random.choice(messages)
        result_color = "#00ff88"
    elif result_data["result"] == "Computer":
        messages = [
            "💀 DEFEATED! RISE UP WARRIOR! 💀",
            "🤖 CPU STRIKES BACK! 🤖",
            "⚔️ BATTLE LOST! REVENGE TIME! ⚔️",
            "💥 CRUSHED! COMEBACK INCOMING! 💥"
        ]
        result_message = random.choice(messages)
        result_color = "#ff4757"
    else:
        messages = [
            "⚖️ EPIC STALEMATE! ⚖️",
            "🤝 MINDS THINK ALIKE! 🤝",
            "🔄 PERFECT BALANCE! 🔄",
            "🎭 MIRROR MATCH! 🎭"
        ]
        result_message = random.choice(messages)
        result_color = "#ffa502"
    
    st.markdown(f'''
        <div class="battle-result">
            <h2 style="color: {result_color}; margin-bottom: 1.5rem; font-family: 'Press Start 2P', cursive;">{result_message}</h2>
            <div style="display: flex; justify-content: space-around; align-items: center; margin: 2rem 0;">
                <div style="text-align: center;">
                    <h3 style="color: #00ff88; font-family: 'Press Start 2P', cursive;">PLAYER</h3>
                    <div style="font-size: 6rem; animation: bounce 2s infinite;">{get_choice_emoji(result_data["user"])}</div>
                    <p style="color: white; font-weight: bold; font-size: 1.2rem;">{result_data["user"].upper()}</p>
                </div>
                <div style="font-size: 3rem; color: #ffeb3b; animation: pulse 1s infinite;">⚔️</div>
                <div style="text-align: center;">
                    <h3 style="color: #ff4757; font-family: 'Press Start 2P', cursive;">CPU</h3>
                    <div style="font-size: 6rem; animation: bounce 2s infinite 0.5s;">{get_choice_emoji(result_data["computer"])}</div>
                    <p style="color: white; font-weight: bold; font-size: 1.2rem;">{result_data["computer"].upper()}</p>
                </div>
            </div>
        </div>
    ''', unsafe_allow_html=True)

# Enhanced Control Panel
st.markdown("---")
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🔄 NEW GAME", key="reset"):
        reset_game()
        st.success("🎮 Game Reset! Ready for Battle!")
        st.rerun()

with col2:
    # Win Rate with visual indicator
    if st.session_state.total_games > 0:
        win_rate = (st.session_state.user_score / st.session_state.total_games) * 100
        if win_rate >= 70:
            rate_color = "#00ff88"
            rate_emoji = "🏆"
        elif win_rate >= 50:
            rate_color = "#ffa502"
            rate_emoji = "⚔️"
        else:
            rate_color = "#ff4757"
            rate_emoji = "💪"
        
        st.markdown(f'''
            <div style="text-align: center; color: {rate_color}; font-weight: bold;">
                <div style="font-size: 2rem;">{rate_emoji}</div>
                <div>WIN RATE</div>
                <div style="font-size: 1.5rem;">{win_rate:.1f}%</div>
            </div>
        ''', unsafe_allow_html=True)

with col3:
    # Random motivation button
    if st.button("💪 MOTIVATE ME!", key="motivate"):
        motivations = [
            "🔥 You're unstoppable!",
            "⚡ Victory is yours!",
            "🏆 Champion mindset!",
            "✨ Believe in yourself!",
            "💥 Dominate the battlefield!",
            "🌟 You've got this!",
            "⚔️ Warrior spirit activated!"
        ]
        st.success(random.choice(motivations))

# Enhanced Battle History with Animations
if st.session_state.game_history:
    st.markdown("### 📜 BATTLE CHRONICLES")
    
    # Show last 5 battles with enhanced visuals
    recent_games = st.session_state.game_history[-5:]
    recent_games.reverse()  # Show newest first
    
    for i, game in enumerate(recent_games):
        if game["result"] == "User":
            result_icon = "🏆"
            border_color = "#00ff88"
            result_text = "VICTORY"
        elif game["result"] == "Computer":
            result_icon = "💀"
            border_color = "#ff4757"
            result_text = "DEFEAT"
        else:
            result_icon = "⚖️"
            border_color = "#ffa502"
            result_text = "DRAW"
        
        st.markdown(f'''
            <div class="history-item" style="border-left-color: {border_color};">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <span style="font-size: 1.2rem;">
                        {result_icon} {get_choice_emoji(game["user"])} VS {get_choice_emoji(game["computer"])}
                    </span>
                    <span style="font-weight: bold; color: {border_color}; font-family: 'Press Start 2P', cursive; font-size: 0.8rem;">
                        {result_text}
                    </span>
                </div>
            </div>
        ''', unsafe_allow_html=True)

# Interactive Game Rules with Gaming Theme
with st.expander("⚔️ BATTLE RULES & STRATEGY GUIDE"):
    st.markdown("""
    ### 🎮 HOW TO DOMINATE:
    
    **🏹 Combat System:**
    - **🪨 ROCK** crushes **✂️ SCISSORS** 
    - **✂️ SCISSORS** cuts **📄 PAPER**
    - **📄 PAPER** wraps **🪨 ROCK**
    - Same weapon = **⚖️ STALEMATE**
    
    **🏆 Scoring System:**
    - **WIN**: +1 Victory Point 💪
    - **LOSE**: CPU gains power 🤖
    - **TIE**: Honor intact ⚖️
    
    **🔥 Special Features:**
    - **WIN STREAKS**: Chain victories for glory!
    - **BEST STREAK**: Your legendary record
    - **WIN RATE**: Measure your dominance
    - **BATTLE HISTORY**: Chronicle your wars
    
    ### 🎯 PRO STRATEGIES:
    - **Random Pattern**: Keep CPU guessing
    - **Psychological Warfare**: Think like your opponent
    - **Streak Building**: Momentum is everything
    - **Adaptive Play**: Learn from defeats
    
    **🚀 Ready to become a legend? Choose your weapon and BATTLE!**
    """)

# Add some breathing room at the bottom
st.markdown("<br><br>", unsafe_allow_html=True)