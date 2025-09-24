# tamil_quiz_app.py
# Run:  streamlit run tamil_quiz_app.py

import streamlit as st

st.set_page_config(page_title="தமிழ் வினாடி வினா", page_icon="🎯")

# ---------------------------------------------------
# 1️⃣ தமிழில் கேள்விகள்
# ---------------------------------------------------
QUESTIONS = [
    {
        "question": "தமிழ் மொழியின் எழுத்துமுறை எது?",
        "choices": ["தமிழ் எழுத்துமுறை", "தேவநாகரி", "கிரந்தம்"],
        "answer": "தமிழ் எழுத்துமுறை",
    },
    {
        "question": "திருக்குறளை எழுதியவர் யார்?",
        "choices": ["அவ்வையார்", "திருவள்ளுவர்", "கம்பர்"],
        "answer": "திருவள்ளுவர்",
    },
    {
        "question": "தமிழ் புத்தாண்டு எவ்வாறு அழைக்கப்படுகிறது?",
        "choices": ["பொங்கல்", "புத்தாண்டு", "தீபாவளி"],
        "answer": "புத்தாண்டு",
    },
    {
        "question": "கண்ணகியும் கோவலனும் குறித்த காப்பியம் எது?",
        "choices": ["சிலப்பதிகாரம்", "மணிமேகலை", "கம்பராமாயணம்"],
        "answer": "சிலப்பதிகாரம்",
    },
    {
        "question": "தமிழகத்தின் கலாச்சாரத் தலைநகரம் என அழைக்கப்படும் நகரம் எது?",
        "choices": ["சென்னை", "மதுரை", "கோயம்புத்தூர்"],
        "answer": "மதுரை",
    },
]

# ---------------------------------------------------
# 2️⃣ Session state தொடக்கம்
# ---------------------------------------------------
if "current_q" not in st.session_state:
    st.session_state.current_q = 0
if "score" not in st.session_state:
    st.session_state.score = 0
if "answers" not in st.session_state:
    st.session_state.answers = {}

# ---------------------------------------------------
# 3️⃣ Quiz Logic
# ---------------------------------------------------
st.title("🎯 தமிழ் வினாடி வினா")

if st.session_state.current_q < len(QUESTIONS):
    q_idx = st.session_state.current_q
    q = QUESTIONS[q_idx]

    st.subheader(f"கேள்வி {q_idx + 1} / {len(QUESTIONS)}")
    st.write(q["question"])

    choice = st.radio("உங்கள் பதிலைத் தேர்ந்தெடுக்கவும்:", q["choices"], key=f"q{q_idx}")

    if st.button("அடுத்து ➡️"):
        # பயனர் பதில் சேமிக்கவும்
        st.session_state.answers[q_idx] = choice
        # மதிப்பெண் புதுப்பிக்கவும்
        if choice == q["answer"]:
            st.session_state.score += 1
        # அடுத்த கேள்விக்குச் செல்லவும்
        st.session_state.current_q += 1
        st.rerun()

else:
    # ---------------------------------------------------
    # 4️⃣ இறுதி மதிப்பெண் & மதிப்பாய்வு
    # ---------------------------------------------------
    score = st.session_state.score
    total = len(QUESTIONS)

    st.header(f"✅ உங்கள் இறுதி மதிப்பெண் : {score}/{total}")

    # Pass / Fail செய்திகள்
    if score >= 3:
        st.success("🎉 வாழ்த்துக்கள்! நீங்கள் தேர்ச்சி பெற்றுள்ளீர்கள் 🌸🌺💐")
    else:
        st.error("😢 மீண்டும் முயற்சிக்கவும்")

    st.markdown("---")
    st.subheader("📌 உங்கள் பதில்கள் - சரிபார்ப்பு")
    for i, q in enumerate(QUESTIONS):
        user_ans = st.session_state.answers.get(i, "பதில் அளிக்கப்படவில்லை")
        correct = q["answer"]
        if user_ans == correct:
            st.write(f"**கேள்வி {i+1}: {q['question']}**  \n✅ உங்கள் பதில்: {user_ans}")
        else:
            st.write(
                f"**கேள்வி {i+1}: {q['question']}**  \n❌ உங்கள் பதில்: {user_ans}  \n✔️ சரியான பதில்: {correct}"
            )

    # ---------------------------------------------------
    # 5️⃣ மறுபடியும் ஆட (Restart)
    # ---------------------------------------------------
    if st.button("மீண்டும் தொடங்கு 🔄"):
        st.session_state.current_q = 0
        st.session_state.score = 0
        st.session_state.answers = {}
        st.rerun()
