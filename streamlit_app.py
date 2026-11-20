import math

import streamlit as st


st.set_page_config(page_title="분수 탐험대", page_icon="🍕", layout="centered")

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
    .hero p, .scene-caption { color: #655b50; }
    .lesson-card {
        background: #fff; border: 1px solid #f1e9dc; border-radius: 20px;
        padding: 1.25rem 1.4rem; margin: .5rem 0 1rem;
        box-shadow: 0 5px 18px rgba(80, 57, 28, .05);
    }
    .scene { display: flex; justify-content: center; padding: 1rem; }
    .round-food {
        display: block; width: min(58vw, 230px); height: auto;
        filter: drop-shadow(0 4px 5px #0002);
    }
    .pizza-image {
        display: block; width: min(68vw, 270px); height: auto;
        filter: drop-shadow(0 5px 6px #0003);
    }
    .tiles {
        display: grid; gap: 4px; width: min(100%, 360px);
        grid-template-columns: repeat(var(--columns), minmax(0, 1fr));
        padding: 8px; border-radius: 14px; background: #59351f;
    }
    .tile {
        min-height: 54px; border-radius: 8px; background: #815138;
        border: 3px solid #59351f;
        box-shadow: inset 1px 2px 3px #ffffff38, inset -2px -3px 4px #30180c55;
    }
    .tile.filled { background: #e8a94e; border-color: #9c5c25; }
    .objects { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px; }
    .object {
        display: grid; place-items: center; width: 58px; height: 58px;
        border-radius: 15px; background: #f1e6d2; font-size: 2rem;
    }
    .object.filled { background: #ffe2a8; }
    .fraction {
        display: inline-flex; flex-direction: column; vertical-align: middle;
        text-align: center; font-size: 1.2rem; font-weight: 700;
        line-height: 1.2; margin: 0 .3rem;
    }
    .fraction span:first-child { border-bottom: 2px solid #493e32; padding: 0 .25rem .1rem; }
    .fraction span:last-child { padding: .1rem .25rem 0; }
    </style>
    """,
    unsafe_allow_html=True,
)


def fraction_html(numerator: int, denominator: int) -> str:
    return (
        '<span class="fraction">'
        f"<span>{numerator}</span><span>{denominator}</span></span>"
    )


def circular_scene_svg(parts: int, colored: int, kind: str) -> str:
    pizza = kind == "pizza"
    center = 120
    radius = 101 if pizza else 106
    slices = []
    for index in range(parts):
        start_angle = -90 + index * 360 / parts
        end_angle = -90 + (index + 1) * 360 / parts
        start_x = center + radius * math.cos(math.radians(start_angle))
        start_y = center + radius * math.sin(math.radians(start_angle))
        end_x = center + radius * math.cos(math.radians(end_angle))
        end_y = center + radius * math.sin(math.radians(end_angle))
        large_arc = 1 if 360 / parts > 180 else 0
        fill = "#f4b942" if index < colored else "#ffe9a8"
        slices.append(
            f'<path d="M {center} {center} L {start_x:.2f} {start_y:.2f} '
            f'A {radius} {radius} 0 {large_arc} 1 {end_x:.2f} {end_y:.2f} Z" '
            f'fill="{fill}" stroke="#fff9e9" stroke-width="4" '
            'stroke-linejoin="round"/>'
        )

    if pizza:
        toppings = "".join(
            f'<circle cx="{x}" cy="{y}" r="8" fill="#c83b2d" stroke="#9e2b23" stroke-width="2"/>'
            for x, y in ((120, 67), (157, 91), (88, 99), (105, 145), (150, 151), (177, 127))
        )
        olives = "".join(
            f'<circle cx="{x}" cy="{y}" r="5" fill="#4d6937" stroke="#354d28" stroke-width="2"/>'
            for x, y in ((134, 91), (72, 126), (164, 112), (132, 174))
        )
        details = (
            '<circle cx="120" cy="120" r="115" fill="#bd7137"/>'
            + "".join(slices)
            + toppings
            + olives
            + '<circle cx="120" cy="120" r="101" fill="none" stroke="#f6d884" stroke-width="4"/>'
            + '<circle cx="120" cy="120" r="2" fill="#fff9e9"/>'
        )
        css_class = "pizza-image"
        label = "토핑이 올라간 피자"
    else:
        if kind == "cookie":
            chips = "".join(
                f'<circle cx="{x}" cy="{y}" r="5" fill="#59351f"/>'
                for x, y in ((88, 82), (147, 75), (76, 134), (126, 116), (166, 145), (107, 171))
            )
            crust, center_fill = "#8b4f2c", "#d99b59"
        elif kind == "pie":
            chips = ""
            crust, center_fill = "#98552e", "#e7ae68"
        else:
            chips = ""
            crust, center_fill = "#dd8737", "#ffe9a8"
        details = (
            f'<circle cx="120" cy="120" r="113" fill="{crust}"/>'
            f'<circle cx="120" cy="120" r="106" fill="{center_fill}"/>'
            + "".join(slices)
            + chips
            + '<circle cx="120" cy="120" r="106" fill="none" stroke="#fff9e9" stroke-width="3"/>'
            + '<circle cx="120" cy="120" r="3" fill="#fff9e9"/>'
        )
        css_class = "round-food"
        label = "똑같이 나눈 둥근 음식"

    return (
        f'<svg class="{css_class}" viewBox="0 0 240 240" role="img" '
        f'aria-label="{label}, {parts}조각 중 {colored}조각 색칠">'
        f"{details}</svg>"
    )


def scene_html(
    name: str,
    parts: int,
    colored: int,
    kind: str,
    emoji: str = "🍫",
) -> str:
    if kind in ("pie", "pizza", "round", "cookie"):
        shape = circular_scene_svg(parts, colored, kind)
    elif kind == "objects":
        objects = "".join(
            f'<span class="object{" filled" if index < colored else ""}">{emoji}</span>'
            for index in range(parts)
        )
        shape = f'<div class="objects" role="img" aria-label="{parts}개 중 {colored}개">{objects}</div>'
    else:
        tiles = "".join(
            f'<span class="tile{" filled" if index < colored else ""}"></span>'
            for index in range(parts)
        )
        columns = min(parts, 4)
        shape = (
            f'<div class="tiles" style="--columns:{columns}" role="img" '
            f'aria-label="{parts}칸 중 {colored}칸 색칠">{tiles}</div>'
        )
    return f'<div class="scene"><div><p class="scene-caption">{name}</p>{shape}</div></div>'


def show_scene(name: str, parts: int, colored: int, kind: str, emoji: str) -> None:
    st.markdown(
        f'<div class="lesson-card">{scene_html(name, parts, colored, kind, emoji)}</div>',
        unsafe_allow_html=True,
    )


st.markdown(
    """
    <div class="hero">
      <h1>🍕 분수 탐험대</h1>
      <p>생활 속 음식과 물건을 살펴보며 분수를 하나씩 배워 봐요!</p>
    </div>
    """,
    unsafe_allow_html=True,
)

lesson_titles = [
    "그림에서 분수 찾기",
    "직접 나누고 색칠하기",
    "어느 쪽이 더 클까?",
    "그림을 분수로 나타내기",
]
lesson_count = len(lesson_titles)
questions_per_lesson = 3
if "lesson_index" not in st.session_state:
    st.session_state.lesson_index = 0
if "question_index" not in st.session_state:
    st.session_state.question_index = 0
if "feedback" not in st.session_state:
    st.session_state.feedback = None

lesson_index = st.session_state.lesson_index
question_index = st.session_state.question_index
if lesson_index < lesson_count:
    st.progress(
        (lesson_index * questions_per_lesson + question_index)
        / (lesson_count * questions_per_lesson),
        text=f"{lesson_index + 1}단계 · 문제 {question_index + 1}/{questions_per_lesson}",
    )
else:
    st.progress(1.0, text="탐험 완료!")

if st.session_state.feedback:
    message, status = st.session_state.feedback
    {
        "success": st.success,
        "warning": st.warning,
        "info": st.info,
    }[status](message)


def advance_question() -> None:
    if st.session_state.question_index + 1 == questions_per_lesson:
        st.session_state.lesson_index += 1
        st.session_state.question_index = 0
    else:
        st.session_state.question_index += 1


def submit_answer(is_correct: bool, correct_message: str, hint: str) -> None:
    if is_correct:
        st.session_state.feedback = (correct_message, "success")
        advance_question()
    else:
        st.session_state.feedback = (hint, "warning")
    st.rerun()


def reveal_answer(message: str) -> None:
    st.session_state.feedback = (message, "info")
    advance_question()
    st.rerun()


if lesson_index < lesson_count:
    st.caption(f"STEP {lesson_index + 1} · {lesson_titles[lesson_index]}")

if lesson_index == 0:
    questions = [
        {
            "name": "피자 한 판",
            "parts": 4,
            "colored": 3,
            "kind": "pizza",
            "emoji": "🍕",
            "options": ["1/4", "3/4", "3/3", "4/3"],
            "answer": "3/4",
        },
        {
            "name": "초콜릿 한 판",
            "parts": 6,
            "colored": 2,
            "kind": "tiles",
            "emoji": "🍫",
            "options": ["2/6", "4/6", "2/4", "6/2"],
            "answer": "2/6",
        },
        {
            "name": "오렌지 한 개",
            "parts": 8,
            "colored": 5,
            "kind": "round",
            "emoji": "🍊",
            "options": ["3/8", "5/8", "5/5", "8/5"],
            "answer": "5/8",
        },
    ]
    question = questions[question_index]
    st.subheader("색칠한 부분은 전체의 얼마일까요?")
    show_scene(**{key: question[key] for key in ("name", "parts", "colored", "kind", "emoji")})
    with st.form(f"lesson_0_question_{question_index}"):
        answer = st.radio(
            "알맞은 분수를 골라 보세요.",
            question["options"],
            key=f"answer_0_{question_index}",
        )
        submitted = st.form_submit_button("정답 확인", type="primary")
    if submitted:
        submit_answer(
            answer == question["answer"],
            f"정답이에요! 색칠한 부분은 {question['answer']}예요.",
            "색칠한 조각 수는 분자, 전체 조각 수는 분모예요. 그림을 다시 세어 보세요.",
        )
    if st.button("잘 모르겠어요 (정답 보기)", key=f"reveal_0_{question_index}"):
        reveal_answer(
            f"정답은 {question['answer']}예요. 색칠한 조각 수가 분자, 전체 조각 수가 분모예요."
        )

elif lesson_index == 1:
    challenges = [
        ("초콜릿", 6, 3, "tiles", "🍫"),
        ("쿠키", 4, 1, "cookie", "🍪"),
        ("피자", 8, 5, "pizza", "🍕"),
    ]
    name, parts, target, kind, emoji = challenges[question_index]
    st.subheader(f"{name}를 {parts}개 조각으로 나눴어요.")
    st.write(f"조각 중 {target}개를 눌러 색칠해 보세요.")
    selected = []
    for row_start in range(0, parts, 4):
        row = st.columns(min(4, parts - row_start))
        for offset, col in enumerate(row):
            piece = row_start + offset
            with col:
                selected.append(
                    st.checkbox(
                        f"{piece + 1}번",
                        key=f"paint_{question_index}_{piece}",
                    )
                )
    colored = sum(selected)
    show_scene(name, parts, colored, kind, emoji)
    if st.button("색칠한 분수 확인", type="primary", key=f"paint_check_{question_index}"):
        submit_answer(
            colored == target,
            f"잘했어요! {parts}조각 중 {target}조각을 색칠해 {target}/{parts}를 만들었어요.",
            f"색칠한 조각이 {target}개인지 다시 확인해 보세요.",
        )
    if st.button("잘 모르겠어요 (정답 보기)", key=f"reveal_1_{question_index}"):
        reveal_answer(
            f"정답은 {target}/{parts}예요. 전체 {parts}조각 중 {target}조각을 색칠하면 돼요."
        )

elif lesson_index == 2:
    comparisons = [
        (("피자 A", 2, 1, "pizza", "🍕"), ("피자 B", 3, 2, "pizza", "🍕"), "오른쪽"),
        (("초콜릿 A", 4, 3, "tiles", "🍫"), ("초콜릿 B", 4, 2, "tiles", "🍫"), "왼쪽"),
        (("파이 A", 6, 3, "pie", "🥧"), ("파이 B", 4, 2, "pie", "🥧"), "같아요"),
    ]
    left, right, correct_answer = comparisons[question_index]
    st.subheader("색칠한 부분이 더 큰 쪽을 찾아보세요.")
    left_col, right_col = st.columns(2)
    with left_col:
        show_scene(*left)
    with right_col:
        show_scene(*right)
    with st.form(f"lesson_2_question_{question_index}"):
        answer = st.radio(
            "어느 쪽이 더 큰가요?",
            ["왼쪽", "오른쪽", "같아요"],
            horizontal=True,
            key=f"answer_2_{question_index}",
        )
        submitted = st.form_submit_button("비교 결과 확인", type="primary")
    if submitted:
        left_fraction = left[2] / left[1]
        right_fraction = right[2] / right[1]
        explanation = (
            "두 그림의 색칠한 비율이 같아요."
            if left_fraction == right_fraction
            else f"왼쪽은 {left[2]}/{left[1]}, 오른쪽은 {right[2]}/{right[1]}예요."
        )
        submit_answer(
            answer == correct_answer,
            f"정답이에요! {explanation}",
            "조각 수만 보지 말고, 각 음식 전체에서 색칠된 부분의 넓이를 비교해 보세요.",
        )
    if st.button("잘 모르겠어요 (정답 보기)", key=f"reveal_2_{question_index}"):
        if left[2] / left[1] == right[2] / right[1]:
            comparison_answer = "두 그림의 색칠한 비율이 같아요."
        else:
            comparison_answer = (
                f"{correct_answer}이 더 커요. 왼쪽은 {left[2]}/{left[1]}, "
                f"오른쪽은 {right[2]}/{right[1]}예요."
            )
        reveal_answer(comparison_answer)

elif lesson_index == 3:
    questions = [
        ("초콜릿", 6, 4, "tiles", "🍫"),
        ("피자", 8, 5, "pizza", "🍕"),
        ("딸기 바구니", 5, 3, "objects", "🍓"),
    ]
    name, parts, colored, kind, emoji = questions[question_index]
    st.subheader(f"{name} 그림을 분수로 나타내 보세요.")
    show_scene(name, parts, colored, kind, emoji)
    with st.form(f"lesson_3_question_{question_index}"):
        numerator = st.number_input(
            "색칠된 조각 수 · 분자",
            0,
            parts,
            0,
            key=f"numerator_{question_index}",
        )
        denominator = st.number_input(
            "전체 조각 수 · 분모",
            1,
            parts,
            1,
            key=f"denominator_{question_index}",
        )
        submitted = st.form_submit_button("분수 확인", type="primary")
    if submitted:
        submit_answer(
            numerator == colored and denominator == parts,
            f"맞아요! 그림은 {colored}/{parts}예요.",
            "색칠된 조각 수와 전체 조각 수를 각각 세어 보세요.",
        )
    if st.button("잘 모르겠어요 (정답 보기)", key=f"reveal_3_{question_index}"):
        reveal_answer(
            f"정답은 {colored}/{parts}예요. 색칠된 조각 {colored}개가 분자, "
            f"전체 조각 {parts}개가 분모예요."
        )

else:
    st.balloons()
    st.success("모든 단계를 마쳤어요! 생활 속에서 분수를 찾아보세요. 🎉")
    st.markdown("### 🏆 분수 탐험 완료!")
    if st.button("처음부터 다시 하기"):
        st.session_state.lesson_index = 0
        st.session_state.question_index = 0
        st.session_state.feedback = None
        st.rerun()
