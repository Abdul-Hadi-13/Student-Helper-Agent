import html as html_lib
import uuid

import streamlit as st

from src.service import create_quiz, create_study_plan, get_safe_reply


st.set_page_config(
    page_title="StudyMate",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)


CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@400;600;800&display=swap');
:root{--bg:#0D1030;--card:rgba(255,255,255,.055);--line:rgba(160,150,255,.2);--text:#EEF0FF;--muted:#AAB0D6;--violet:#7C6CFF;--aqua:#3EE6C1;--gold:#FFC65C;}
.stApp{background:radial-gradient(ellipse at 15% 0%,rgba(124,108,255,.30),transparent 45%),radial-gradient(ellipse at 95% 30%,rgba(62,230,193,.14),transparent 40%),var(--bg);color:var(--text);}
.stApp h1,.stApp h2,.stApp h3,.stApp p,.stApp button{font-family:'Sora',sans-serif;}
header[data-testid="stHeader"]{background:transparent;}
section[data-testid="stSidebar"]{background:#090B24;border-right:1px solid var(--line);}
section[data-testid="stSidebar"] [role="radiogroup"] label{width:100%;padding:.55rem .8rem;border-radius:12px;transition:background .25s,transform .25s;}
section[data-testid="stSidebar"] [role="radiogroup"] label:hover{background:var(--card);transform:translateX(5px);}
section[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked){background:linear-gradient(90deg,rgba(124,108,255,.4),rgba(62,230,193,.08));}
.brand{font:800 1.5rem 'Sora',sans-serif;background:linear-gradient(90deg,var(--aqua),var(--violet),var(--gold),var(--aqua));background-size:300%;-webkit-background-clip:text;color:transparent;animation:flow 8s linear infinite;}
@keyframes flow{to{background-position:300%;}}
.hero{display:flex;align-items:center;justify-content:space-between;gap:2rem;flex-wrap:wrap;overflow:hidden;padding:3rem;border-radius:32px;border:1px solid var(--line);background:linear-gradient(135deg,#252070,#151A4A 55%,#103B50);box-shadow:0 30px 70px rgba(0,0,0,.35);margin-bottom:1.5rem;}
.hero .copy{flex:1 1 340px;}
.hero h1{font-size:clamp(2rem,4vw,3.3rem);line-height:1.15;font-weight:800;color:#fff;padding:0 0 1rem;}
.hero h1 span{background:linear-gradient(transparent 68%,rgba(255,198,92,.55) 68%) no-repeat;background-size:0 100%;animation:mark 1.2s .4s ease forwards;}
@keyframes mark{to{background-size:100% 100%;}}
.hero p{color:var(--muted);max-width:560px;}
.orbit{position:relative;width:230px;height:230px;margin:auto;}
.core{position:absolute;inset:75px;border-radius:50%;display:grid;place-items:center;font-size:2.4rem;background:linear-gradient(135deg,var(--violet),var(--aqua));animation:pulse 3s ease-in-out infinite;}
@keyframes pulse{50%{box-shadow:0 0 0 18px rgba(124,108,255,.14),0 0 60px rgba(62,230,193,.45);}}
.ring{position:absolute;inset:0;border:1px dashed var(--line);border-radius:50%;animation:spin 16s linear infinite;}
.ring.two{inset:38px;animation:spin 10s linear infinite reverse;}
.ring b{position:absolute;top:-9px;left:calc(50% - 9px);width:18px;height:18px;border-radius:50%;background:var(--gold);box-shadow:0 0 18px var(--gold);}
.ring.two b{background:var(--aqua);box-shadow:0 0 18px var(--aqua);}
@keyframes spin{to{transform:rotate(360deg);}}
.title{font:800 1.5rem 'Sora',sans-serif;margin:2rem 0 1rem;}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:1rem;}
.flip{height:190px;perspective:900px;}
.inner{position:relative;height:100%;transform-style:preserve-3d;transition:transform .7s cubic-bezier(.3,1.4,.5,1);}
.flip:hover .inner,.flip:focus .inner{transform:rotateY(180deg);}
.face{position:absolute;inset:0;backface-visibility:hidden;border-radius:22px;border:1px solid var(--line);background:var(--card);border-top:3px solid var(--c);padding:1.4rem;display:flex;flex-direction:column;justify-content:center;}
.face strong{font-size:1.15rem;}.face i{font-size:2.2rem;font-style:normal;}
.back{transform:rotateY(180deg);background:linear-gradient(145deg,#2B2673,#14404F);}
.step,.note{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:1.1rem 1.2rem;}
.step em{display:block;font:800 2rem 'Sora',sans-serif;font-style:normal;color:var(--violet);}
.note{color:var(--muted);margin:.6rem 0;}
.marquee{overflow:hidden;margin-top:2rem;}
.track{display:flex;width:max-content;animation:slide 25s linear infinite;}
.marquee:hover .track{animation-play-state:paused;}
.track span{margin-right:.8rem;padding:.6rem 1.1rem;border-radius:99px;border:1px solid var(--line);background:var(--card);white-space:nowrap;}
@keyframes slide{to{transform:translateX(-50%);}}
details{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:.9rem 1.1rem;margin-bottom:.6rem;}
summary{cursor:pointer;font-weight:600;}
.foot{text-align:center;color:var(--muted);border-top:1px solid var(--line);margin-top:2.5rem;padding-top:1.2rem;}
[class*="st-key-panel"]{background:var(--card);border:1px solid var(--line);border-radius:24px;padding:1.5rem;}
.stButton>button{border:0;border-radius:14px;color:#fff;font-weight:600;background:linear-gradient(110deg,#6655F0,#7C6CFF,#168F8A,#6655F0);background-size:300%;transition:background-position .7s,transform .2s,box-shadow .3s;}
.stButton>button:hover{color:#fff;background-position:100%;transform:translateY(-3px);box-shadow:0 12px 30px rgba(124,108,255,.45);}
[data-testid="stChatMessage"]{background:var(--card);border:1px solid var(--line);border-radius:18px;animation:rise .4s ease both;}
.plan-item{background:var(--card);border-left:4px solid var(--aqua);border-radius:14px;padding:.9rem 1.1rem;margin-bottom:.6rem;animation:rise .5s ease both;}
@keyframes rise{from{opacity:0;transform:translateY(16px);}}
.success-box,.try-box{border-radius:14px;padding:1rem;margin:.6rem 0;animation:rise .4s ease both;}
.success-box{background:rgba(62,230,193,.13);border:1px solid var(--aqua);}
.try-box{background:rgba(255,198,92,.11);border:1px dashed var(--gold);}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important;}.hero h1 span{background-size:100% 100%;}}
</style>
"""


def html(markup):
    # Strip indentation so Markdown does not treat HTML as a code block.
    st.markdown("".join(x.strip() for x in markup.splitlines()), unsafe_allow_html=True)


def hero(title, highlight, text, icon):
    html(f"""<div class="hero"><div class="copy"><h1>{title} <span>{highlight}</span></h1><p>{text}</p></div>
    <div class="orbit"><div class="ring"><b></b></div><div class="ring two"><b></b></div><div class="core">{icon}</div></div></div>""")


st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


def init_state():
    if "thread_id" not in st.session_state:
        st.session_state.thread_id = str(uuid.uuid4())

    if "messages" not in st.session_state:
        st.session_state.messages = []

    if "recent_plan" not in st.session_state:
        st.session_state.recent_plan = None

    if "quiz_questions" not in st.session_state:
        st.session_state.quiz_questions = []

    if "quiz_answers" not in st.session_state:
        st.session_state.quiz_answers = {}

    if "quiz_submitted" not in st.session_state:
        st.session_state.quiz_submitted = False


init_state()


def new_conversation():
    st.session_state.thread_id = str(uuid.uuid4())
    st.session_state.messages = []
    st.success("Fresh start! What would you like to learn?")


def get_agent_reply(question: str) -> str:
    config = {"configurable": {"thread_id": st.session_state.thread_id}}
    return get_safe_reply(question, config)


def render_sidebar():
    with st.sidebar:
        html('<div class="brand">🎓 StudyMate</div><p>Your friendly learning companion</p>')
        page = st.radio(
            "Choose a space",
            ["🏠 Home", "💬 Ask StudyMate", "📅 Study Planner", "🧠 Quick Quiz"],
            label_visibility="collapsed",
        )
        html('<div class="note">Break big topics into small goals. Review them after one day to help them stick.</div>')
        if st.button("🔄 Start fresh chat", use_container_width=True):
            new_conversation()
    return page


def render_home():
    hero("Learn smarter,", "one question at a time.",
         "Ask anything, build a study plan, or test yourself with a quick quiz. Pick a space from the sidebar to begin.", "🎓")

    cards = [
        ("💬", "Ask freely", "Clear answers in plain language, with follow-ups that remember your chat.", "var(--violet)"),
        ("📅", "Plan your study", "Turn topics into a plan with time estimates and a practical tip.", "var(--aqua)"),
        ("🧠", "Practice fast", "Answer one question and see why the answer is right.", "var(--gold)"),
    ]
    flips = "".join(
        f'<div class="flip" tabindex="0" style="--c:{c}"><div class="inner"><div class="face"><i>{i}</i><strong>{t}</strong></div>'
        f'<div class="face back">{d}</div></div></div>' for i, t, d, c in cards)
    html(f'<div class="title">What you can do</div><div class="grid">{flips}</div>')

    steps = [("Ask", "Start with whatever confuses you."), ("Plan", "Set your topics and hours."),
             ("Practice", "Quiz yourself on what you studied.")]
    items = "".join(f'<div class="step"><em>{n}</em><strong>{t}</strong><p>{d}</p></div>'
                    for n, (t, d) in enumerate(steps, 1))
    html(f'<div class="title">Your study loop</div><div class="grid">{items}</div>')

    prompts = "".join(f"<span>{p}</span>" for p in [
        "✨ Explain recursion simply", "📚 Make a 3-day plan", "🧩 Quiz me on Python",
        "⏰ How long should I study?", "💡 Give me an example"])
    html(f'<div class="marquee"><div class="track">{prompts}{prompts}</div></div>')

    html("""<div class="title">Common questions</div>
    <details><summary>Does StudyMate remember my chat?</summary><p>Follow-up questions stay connected until you start a fresh chat.</p></details>
    <details><summary>How do I get a simpler answer?</summary><p>Add “explain simply” or ask for an example.</p></details>
    <details><summary>How do I add several topics to a plan?</summary><p>Separate them with commas in the Study Planner.</p></details>
    <div class="foot">Made for curious minds ✨</div>""")


def render_chat():
    hero("Let’s figure it", "out together.", "Ask about meanings, study time, practice questions, or anything confusing.", "💬")

    starter = None
    if not st.session_state.messages:
        ideas = ["Explain loops simply", "Give me a study tip", "Quiz me on Python"]
        for col, idea in zip(st.columns(3), ideas):
            if col.button(idea, use_container_width=True):
                starter = idea

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_input = st.chat_input("Type your question here...") or starter

    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})

        with st.chat_message("user"):
            st.markdown(user_input)

        with st.chat_message("assistant"):
            with st.spinner("Thinking and checking..."):
                reply = get_agent_reply(user_input)
            st.markdown(reply)

        st.session_state.messages.append({"role": "assistant", "content": reply})


def render_planner():
    hero("Turn a big goal", "into a simple plan.", "Add your topics and get a plan with time estimates and one practical tip.", "📅")

    with st.container(key="panel_input"):

        topics_text = st.text_area(
            "What do you want to study?",
            placeholder="Example: Python basics, functions, lists, loops",
            height=90,
        )
        hours = st.slider("Hours you can give to each topic", 0.5, 6.0, 2.0, 0.5)
        extra = st.text_input(
            "Anything else to include? (optional)",
            placeholder="Example: keep it beginner-friendly",
        )

        generate = st.button("✨ Create my plan", use_container_width=True)

    if generate:
        topics = [item.strip() for item in topics_text.split(",") if item.strip()]

        if not topics:
            st.warning("Please add at least one topic.")
            return

        with st.spinner("Building and checking your plan..."):
            plan, message = create_study_plan(topics, hours, extra)

        st.session_state.recent_plan = plan
        if message:
            st.warning(message)

    plan = st.session_state.recent_plan

    if plan:
        st.write("")
        st.markdown("### 📌 Your study plan")

        for number, topic in enumerate(plan.topics, start=1):
            st.markdown(
                f"""
                <div class="plan-item">
                    <strong>{number}. {html_lib.escape(str(topic))}</strong>
                </div>
                """,
                unsafe_allow_html=True,
            )

        m1, m2 = st.columns(2)
        with m1:
            st.metric("Time per topic", f"{plan.hours_per_topic} hours")
        with m2:
            st.metric("Total time", f"{plan.total_hours} hours")

        st.markdown(
            f"""
            <div class="success-box">💡 Study tip: {html_lib.escape(plan.tip)}</div>
            """,
            unsafe_allow_html=True,
        )


def render_quiz():
    hero("Test yourself", "in 60 seconds.", "Pick a topic, answer one question, and get a quick explanation.", "🧠")

    with st.container(key="panel_quiz_input"):

        topic = st.text_input(
            "Quiz me about",
            value="Python",
            placeholder="Example: machine learning, AI basics, Data Science",
        )
        make_quiz = st.button("🧠 Generate quiz", use_container_width=True)

    if make_quiz:
        if not topic.strip():
            st.warning("Please enter a topic.")
            return

        with st.spinner("Creating and checking a question..."):
            question, message = create_quiz(topic)

        if message:
            st.session_state.quiz_questions = []
            st.warning(message)
            return

        st.session_state.quiz_questions = [question]
        st.session_state.quiz_answers = {}
        st.session_state.quiz_submitted = False
        st.session_state.pop("quiz_answer", None)

    if not st.session_state.quiz_questions:
        st.markdown(
            """
            <div class="try-box">
                Choose a topic above and generate a question to start practicing.
            </div>
            """,
            unsafe_allow_html=True,
        )
        return

    question = st.session_state.quiz_questions[0]
    options = {
        "A": question.option_a,
        "B": question.option_b,
        "C": question.option_c,
        "D": question.option_d,
    }

    st.write("")
    st.markdown(f"### {question.question}")

    selected = st.radio(
        "Choose your answer",
        options=list(options.keys()),
        format_func=lambda key: f"{key}. {options[key]}",
        key="quiz_answer",
        index=None,
    )

    submit = st.button("✅ Check answer", use_container_width=True)

    if submit:
        if selected is None:
            st.warning("Please choose an answer first.")
        else:
            st.session_state.quiz_submitted = True
            st.session_state.quiz_answers["selected"] = selected

    if st.session_state.quiz_submitted:
        selected_answer = st.session_state.quiz_answers.get("selected")
        correct = question.correct_option.strip().upper()

        if selected_answer == correct:
            st.markdown(
                '<div class="success-box">🎉 Correct! Nice work.</div>',
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                f'<div class="try-box">Not quite — the correct answer is <strong>{correct}</strong>. That’s how learning works.</div>',
                unsafe_allow_html=True,
            )

        st.markdown(f"**Why:** {question.short_explanation}")


def main():
    page = render_sidebar()

    if page == "🏠 Home":
        render_home()
    elif page == "💬 Ask StudyMate":
        render_chat()
    elif page == "📅 Study Planner":
        render_planner()
    else:
        render_quiz()


if __name__ == "__main__":
    main()