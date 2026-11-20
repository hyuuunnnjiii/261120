import streamlit as st


st.set_page_config(
    page_title="분수 탐험대",
    page_icon="🍰",
    layout="centered",
)

st.markdown(
    """
    <style>
    html, body, [class*="css"] { font-family: sans-serif; }
    .stApp { background: linear-gradient(180deg, #fffaf0 0%, #fff 42%); }
    .block-container { max-width: 860px; padding-top: 2rem; }
    .hero {
        padding: 1.5rem 1.7rem; border-radius: 24px;
        background: linear-gradient(120deg, #fff0c2, #ffe2d6);
        margin-bottom: 1.25rem;
    }
    .hero p { color: #655b50; margin-bottom: 0; }
    .lesson-card {
        background: #fff; border: 1px solid #f1e9dc; border-radius: 20px;
        padding: 1.25rem 1.4rem; margin: .5rem 0 1rem;
        box-shadow: 0 5px 18px rgba(80, 57, 28, .05);
    }
    .fraction-bar {
        display: flex; gap: 5px; width: 100%; margin: 1.1rem 0;
    }
    .fraction-part {
        height: 74px; flex: 1; border: 2px solid #b8c5d6;
        border-radius: 10px; background: #f5f7fb;
    }
    .fraction-part.filled { background: #ffbd59; border-color: #f0a52e; }
    .fraction-part.filled.alt { background: #8bc9bb; border-color: #64ae9e; }
    .fraction-caption { color: #665c50; font-size: .95rem; }
    .fraction-equation {
        display: inline-flex; flex-direction: column; vertical-align: middle;
        text-align: center; font-size: 1.35rem; font-weight: 700;
        line-height: 1.2; margin: 0 .25rem;
    }
    .fraction-equation span:first-child {
        border-bottom: 2px solid #493e32; padding: 0 .25rem .1rem;
    }
    .fraction-equation span:last-child { padding: .1rem .25rem 0; }
    </style>
    """,
    unsafe_allow_html=True,
)


def bar_html(parts: int, colored: int, color: str = "orange") -> str:
    segments = "".join(
        '<span class="fraction-part'
        + (" filled" if index < colored else "")
        + (" alt" if color == "green" and index < colored else "")
        + '"></span>'
        for index in range(parts)
    )
    return (
        f'<div class="fraction-bar" role="img" '
        f'aria-label="{parts}칸 중 {colored}칸 색칠">{segments}</div>'
    )


def draw_bar(parts: int, colored: int, color: str = "orange") -> None:
    st.markdown(bar_html(parts, colored, color), unsafe_allow_html=True)


def fraction_text(numerator: int, denominator: int) -> str:
    return (
        '<span class="fraction-equation">'
        f"<span>{numerator}</span><span>{denominator}</span></span>"
    )


if "solved_lessons" not in st.session_state:
    st.session_state.solved_lessons = set()
if "lesson_feedback" not in st.session_state:
    st.session_state.lesson_feedback = {}

lesson_names = [
    "1. 그림에서 분수 찾기",
    "2. 막대를 나누고 색칠하기",
    "3. 색칠한 만큼 비교하기",
    "4. 그림을 분수로 나타내기",
]

st.markdown(
    """
    <div class="hero">
      <h1>🍰 분수 탐험대</h1>
      <p>나누고, 색칠하고, 비교하다 보면 분수가 쉬워져요!</p>
    </div>
    """,
    unsafe_allow_html=True,
)

completed = st.session_state.solved_lessons
st.progress(len(completed) / len(lesson_names), text=f"탐험 진행 {len(completed)} / 4")
st.caption("순서대로 도전해 보세요. 원하는 단계를 다시 살펴봐도 좋아요!")

selected_lesson = st.radio(
    "학습 단계",
    lesson_names,
    horizontal=False,
    label_visibility="collapsed",
)
lesson_index = lesson_names.index(selected_lesson)
if lesson_index in completed:
    st.success("이 단계는 완료했어요! 다시 풀어보며 복습해도 좋아요.")


if lesson_index == 0:
    st.caption("STEP 1 · 그림과 분수 연결하기")
    st.subheader("막대를 똑같이 4칸으로 나눴어요.")
    st.markdown(
        '<div class="lesson-card">'
        + bar_html(4, 3)
        + '<p class="fraction-caption">색칠한 조각은 모두 몇 조각 중 몇 조각일까요?</p>'
        + "</div>",
        unsafe_allow_html=True,
    )
    with st.form("lesson_one"):
        answer = st.radio(
            "알맞은 분수를 골라 보세요.",
            ["1/4", "3/4", "4/3", "1/3"],
            horizontal=True,
        )
        submitted = st.form_submit_button("정답 확인하기", type="primary")
    if submitted:
        if answer == "3/4":
            st.session_state.solved_lessons.add(0)
            st.session_state.lesson_feedback[0] = (
                "정답이에요! 전체 4조각 중 색칠한 3조각을 분수로 쓰면 3/4예요.",
                True,
            )
        else:
            st.session_state.lesson_feedback[0] = (
                "다시 세어 볼까요? 아래 숫자는 전체 조각 수, 위 숫자는 색칠한 조각 수예요.",
                False,
            )

elif lesson_index == 1:
    st.caption("STEP 2 · 분수 직접 만들어 보기")
    st.subheader("막대를 나누고, 원하는 칸을 색칠해 보세요.")
    st.markdown(
        '<div class="lesson-card"><p>분모는 막대를 똑같이 나눈 칸의 수, '
        "분자는 그중 색칠한 칸의 수예요.</p></div>",
        unsafe_allow_html=True,
    )
    denominator = st.slider("막대를 몇 칸으로 나눌까요?", 2, 8, 5, key="bar_denominator")
    st.write("아래 칸을 눌러 색칠해 보세요.")
    cells = st.columns(denominator)
    colored = 0
    for index, cell in enumerate(cells):
        with cell:
            if st.checkbox(
                f"{index + 1}번 칸",
                key=f"bar_part_{denominator}_{index}",
                help=f"{index + 1}번 칸을 색칠하거나 색칠을 지워요.",
            ):
                colored += 1
    draw_bar(denominator, colored)
    st.markdown(
        f'<p class="fraction-caption">지금 만든 분수: {fraction_text(colored, denominator)}</p>',
        unsafe_allow_html=True,
    )
    st.info("도전 과제: 막대를 5칸으로 나누고, 그중 3칸을 색칠해 보세요.")
    if st.button("도전 과제 확인하기", type="primary", key="check_bar"):
        if denominator == 5 and colored == 3:
            st.session_state.solved_lessons.add(1)
            st.session_state.lesson_feedback[1] = (
                "멋져요! 5칸 중 3칸을 색칠해 3/5를 만들었어요.",
                True,
            )
        else:
            st.session_state.lesson_feedback[1] = (
                "아직 도전 과제와 달라요. 5칸으로 나누고 색칠한 칸을 3개로 맞춰 보세요.",
                False,
            )

elif lesson_index == 2:
    st.caption("STEP 3 · 분수의 크기 비교하기")
    st.subheader("어느 쪽이 더 많이 색칠되었을까요?")
    st.markdown(
        '<div class="lesson-card"><p>왼쪽</p>'
        + bar_html(4, 3)
        + "<p>오른쪽</p>"
        + bar_html(3, 2, color="green")
        + "</div>",
        unsafe_allow_html=True,
    )
    with st.form("lesson_three"):
        answer = st.radio(
            "더 큰 분수를 골라 보세요.",
            ["왼쪽이 더 커요", "오른쪽이 더 커요", "두 분수는 같아요"],
        )
        submitted = st.form_submit_button("비교 결과 확인하기", type="primary")
    if submitted:
        if answer == "왼쪽이 더 커요":
            st.session_state.solved_lessons.add(2)
            st.session_state.lesson_feedback[2] = (
                "정답이에요! 3/4는 2/3보다 커요. 12칸으로 생각하면 9/12와 8/12예요.",
                True,
            )
        else:
            st.session_state.lesson_feedback[2] = (
                "색칠한 넓이를 다시 비교해 보세요. 같은 크기의 막대로 보면 어느 쪽이 더 많이 색칠되었나요?",
                False,
            )

else:
    st.caption("STEP 4 · 그림을 분수로 나타내기")
    st.subheader("그림을 보고 알맞은 분수를 써 보세요.")
    st.markdown(
        '<div class="lesson-card">'
        + bar_html(8, 5)
        + '<p class="fraction-caption">색칠한 부분은 전체의 얼마일까요?</p></div>',
        unsafe_allow_html=True,
    )
    with st.form("lesson_four"):
        numerator = st.number_input("색칠한 칸 수 (분자)", min_value=0, max_value=8, value=1)
        denominator = st.number_input("전체 칸 수 (분모)", min_value=1, max_value=12, value=2)
        submitted = st.form_submit_button("분수 확인하기", type="primary")
    if submitted:
        if numerator == 5 and denominator == 8:
            st.session_state.solved_lessons.add(3)
            st.session_state.lesson_feedback[3] = (
                "정확해요! 전체 8칸 중 5칸이 색칠되어 있으니 5/8이에요. 분수 탐험을 모두 마쳤어요! 🎉",
                True,
            )
        else:
            st.session_state.lesson_feedback[3] = (
                "칸을 하나씩 세어 보세요. 색칠한 칸은 분자, 전체 칸은 분모에 써요.",
                False,
            )

feedback = st.session_state.lesson_feedback.get(lesson_index)
if feedback:
    message, is_correct = feedback
    (st.success if is_correct else st.warning)(message)

if len(st.session_state.solved_lessons) == len(lesson_names):
    st.balloons()
    st.markdown("### 🏆 분수 탐험 완료!")
