import math
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(page_title="분수 탐험대", page_icon="🍕", layout="centered")
fraction_drag_match = components.declare_component(
    "fraction_drag_match",
    path=str(Path(__file__).parent / "fraction_drag_match"),
)

st.markdown(
    """
    <style>
    html, body, [class*="css"] { font-family: sans-serif; }
    .stApp {
        color-scheme: light;
        --text-color: #352b3e;
        --background-color: #fffaf0;
        --secondary-background-color: #fff;
        --primary-color: #70428c;
        color: #352b3e;
        background:
            radial-gradient(circle at 8% 12%, #ffe6f1 0 7%, transparent 7.5%),
            radial-gradient(circle at 92% 18%, #dff5ff 0 8%, transparent 8.5%),
            linear-gradient(180deg, #fffaf0 0%, #fff 48%);
    }
    .stApp [data-testid="stMarkdownContainer"],
    .stApp [data-testid="stWidgetLabel"],
    .stApp [data-testid="stCaptionContainer"],
    .stApp [data-testid="stRadio"] label {
        color: #352b3e;
    }
    .stApp input,
    .stApp textarea,
    .stApp [role="combobox"] {
        color: #352b3e;
        background-color: #fff;
        color-scheme: light;
    }
    .block-container { max-width: 860px; padding-top: 1.5rem; }
    .hero {
        position: relative; overflow: hidden;
        padding: 1.5rem 1.7rem; border: 3px solid #fff;
        border-radius: 28px;
        background: linear-gradient(120deg, #fff0a8, #ffd9e8 58%, #d8f2ff);
        box-shadow: 0 8px 20px #a6724230; margin-bottom: 1.25rem;
    }
    .hero h1 { color: #533f73; font-size: 2.45rem; }
    .hero p, .scene-caption { color: #55485e; font-size: 1.05rem; }
    .hero::after {
        content: "⭐ 🍓"; position: absolute; right: 1.1rem; top: .8rem;
        font-size: 1.8rem; transform: rotate(8deg);
    }
    .lesson-card {
        background: #fff; border: 2px solid #f6e8ff; border-radius: 24px;
        padding: 1.25rem 1.4rem; margin: .5rem 0 1rem;
        box-shadow: 0 6px 16px rgba(98, 68, 128, .09); color: #352b3e;
    }
    .scene { display: flex; justify-content: center; padding: .8rem .4rem; }
    .color-guide {
        display: flex; flex-wrap: wrap; justify-content: center;
        gap: .55rem; margin-top: .7rem; color: #493e32;
        font-size: .95rem; font-weight: 700;
    }
    .color-note {
        display: inline-flex; align-items: center; gap: .4rem;
        padding: .4rem .7rem; border: 2px solid #f0dfc7;
        border-radius: 999px; background: #fffaf0;
    }
    .color-dot {
        display: inline-block; width: 20px; height: 20px;
        border: 2px solid #6b5b4b; border-radius: 50%;
    }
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
    .object.filled { background: #f39b42; }
    .fraction {
        display: inline-flex; flex-direction: column; vertical-align: middle;
        text-align: center; font-size: 1.2rem; font-weight: 700;
        line-height: 1.2; margin: 0 .3rem;
    }
    .fraction span:first-child { border-bottom: 2px solid #493e32; padding: 0 .25rem .1rem; }
    .fraction span:last-child { padding: .1rem .25rem 0; }
    .comparison-visual {
        display: flex; align-items: center; justify-content: center;
        gap: .45rem;
    }
    .comparison-visual .round-food, .comparison-visual .pizza-image {
        width: min(29vw, 140px);
    }
    .comparison-visual .tiles {
        width: min(100%, 150px); gap: 3px; padding: 5px;
    }
    .comparison-visual .tile { min-height: 38px; border-width: 2px; }
    .comparison-fraction {
        display: flex; flex-direction: column; align-items: center;
        padding: .5rem .65rem; border: 2px solid #f4d98d;
        border-radius: 16px; background: #fff5cd;
        box-shadow: 0 3px 8px #8c682322; color: #352b3e;
    }
    .comparison-fraction small { color: #675a42; font-weight: 700; }
    .treasure-card .pizza-image, .treasure-card .round-food {
        width: min(24vw, 115px);
    }
    .treasure-card .tiles {
        width: min(100%, 135px); gap: 2px; padding: 4px;
    }
    .treasure-card .tile { min-height: 28px; border-width: 2px; }
    .fraction-train {
        display: flex; flex-wrap: wrap; align-items: center;
        justify-content: center; gap: .45rem; margin: 1rem 0 1.25rem;
        padding: 1rem; border-radius: 22px;
        background: linear-gradient(90deg, #dff3ff, #f8e6ff, #fff1bd);
        color: #352b3e;
    }
    .train-engine, .train-card {
        display: inline-flex; align-items: center; justify-content: center;
        min-width: 58px; min-height: 52px; border: 3px solid #fff;
        border-radius: 16px; background: #fff; font-size: 1.2rem;
        font-weight: 800; box-shadow: 0 3px 8px #493e3222;
    }
    .train-engine { font-size: 2rem; background: #ffe2a8; }
    .story-card {
        padding: 1rem 1.2rem; border: 2px solid #f4d98d;
        border-radius: 20px; background: #fff5cd;
        font-size: 1.1rem; line-height: 1.7;
    }
    [data-testid="stButton"] button, [data-testid="stFormSubmitButton"] button {
        min-height: 2.8rem; border-radius: 16px; font-weight: 700;
    }
    [data-testid="stProgressBar"] > div > div {
        background: linear-gradient(90deg, #ffae57, #ff78a6, #8b8ce8);
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def fraction_html(numerator: int, denominator: int) -> str:
    return (
        '<span class="fraction">'
        f"<span>{numerator}</span><span>{denominator}</span></span>"
    )


def fraction_choices(numerator: int, denominator: int, question_index: int) -> list[str]:
    correct = f"{numerator}/{denominator}"
    candidates = [
        correct,
        f"{denominator - numerator}/{denominator}",
        f"{numerator}/{max(1, denominator - 1)}",
        f"{denominator}/{numerator}",
        f"{min(denominator, numerator + 1)}/{denominator}",
        f"{denominator - 1}/{denominator}",
        f"1/{denominator}",
    ]
    choices = list(dict.fromkeys(candidates))[:4]
    correct_position = (question_index + numerator) % len(choices)
    choices.remove(correct)
    choices.insert(correct_position, correct)
    return choices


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
        fill = "#e87545" if index < colored else "#fff0cc"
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
    show_fraction: bool = False,
) -> str:
    if kind in ("pie", "pizza", "round", "cookie"):
        shape = circular_scene_svg(parts, colored, kind)
        filled_color = "#e87545"
        unfilled_color = "#fff0cc"
    elif kind == "objects":
        objects = "".join(
            f'<span class="object{" filled" if index < colored else ""}">{emoji}</span>'
            for index in range(parts)
        )
        shape = f'<div class="objects" role="img" aria-label="{parts}개 중 {colored}개">{objects}</div>'
        filled_color = "#f39b42"
        unfilled_color = "#f1e6d2"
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
        filled_color = "#e8a94e"
        unfilled_color = "#815138"
    legend = (
        '<div class="color-guide">'
        '<span class="color-note"><i class="color-dot" '
        f'style="background:{filled_color}"></i>색칠한 곳</span>'
        '<span class="color-note"><i class="color-dot" '
        f'style="background:{unfilled_color}"></i>아직 안 칠한 곳</span>'
        "</div>"
    )
    if show_fraction:
        shape = (
            '<div class="comparison-visual">'
            f"{shape}<div class=\"comparison-fraction\">"
            f"{fraction_html(colored, parts)}<small>이 그림의 분수</small></div></div>"
        )
    return (
        f'<div class="scene"><div><p class="scene-caption">{name}</p>'
        f"{shape}{legend}</div></div>"
    )


def show_scene(
    name: str,
    parts: int,
    colored: int,
    kind: str,
    emoji: str,
    show_fraction: bool = False,
) -> None:
    st.markdown(
        f'<div class="lesson-card">'
        f"{scene_html(name, parts, colored, kind, emoji, show_fraction)}</div>",
        unsafe_allow_html=True,
    )


st.markdown(
    """
    <div class="hero">
      <h1>🍕 분수 탐험대</h1>
      <p>피자도 나누고, 초콜릿도 나누며 분수를 찾아봐요!</p>
    </div>
    """,
    unsafe_allow_html=True,
)

lesson_titles = [
    "그림 찾기와 반쪽 보물찾기",
    "직접 나누고 분수 만들기",
    "크기 비교와 분수 기차",
    "그림 잇기와 소풍 이야기",
]
lesson_count = len(lesson_titles)
questions_per_lesson = 3
if "lesson_index" not in st.session_state:
    st.session_state.lesson_index = 0
if "question_index" not in st.session_state:
    st.session_state.question_index = 0
if "feedback" not in st.session_state:
    st.session_state.feedback = None
if "help_state" not in st.session_state:
    st.session_state.help_state = None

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
    st.session_state.help_state = None
    if is_correct:
        st.session_state.feedback = (correct_message, "success")
        advance_question()
    else:
        st.session_state.feedback = (hint, "warning")
    st.rerun()


def show_help_choices(question_key: str, hint: str, answer: str) -> None:
    help_state = st.session_state.help_state
    if help_state and help_state["question"] == question_key:
        st.info(f"💡 힌트: {help_state['hint']}")
        retry_col, skip_col = st.columns(2)
        with retry_col:
            if st.button("다시 풀어볼래요", key=f"retry_{question_key}"):
                st.session_state.feedback = (help_state["hint"], "info")
                st.session_state.help_state = None
                st.rerun()
        with skip_col:
            if st.button("다음 문제로 넘어갈래요", key=f"skip_{question_key}"):
                st.session_state.feedback = (
                    f"정답을 볼게요! {help_state['answer']}",
                    "info",
                )
                st.session_state.help_state = None
                advance_question()
                st.rerun()
        return

    if help_state:
        st.session_state.help_state = None
    if st.button("잘 모르겠어요 🤔", key=f"help_{question_key}"):
        st.session_state.feedback = None
        st.session_state.help_state = {
            "question": question_key,
            "hint": hint,
            "answer": answer,
        }
        st.rerun()


if lesson_index < lesson_count:
    st.caption(f"{lesson_index + 1}단계 · {lesson_titles[lesson_index]}")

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
    ]
    if question_index == 2:
        treasure_pictures = [
            ("피자", 4, 2, "pizza", "🍕"),
            ("초콜릿", 6, 2, "tiles", "🍫"),
            ("오렌지", 6, 3, "round", "🍊"),
        ]
        st.subheader("🕵️ 반쪽 그림 보물을 찾아라!")
        st.write("딱 반만 색칠된 그림을 모두 골라요. 여러 개 골라도 돼요!")
        picture_cols = st.columns(3)
        for column, (name, parts, colored, kind, emoji) in zip(
            picture_cols, treasure_pictures
        ):
            with column:
                st.markdown(
                    f'<div class="treasure-card">'
                    f"{scene_html(name, parts, colored, kind, emoji)}</div>",
                    unsafe_allow_html=True,
                )
        with st.form("half_treasure_form"):
            selected = st.multiselect(
                "반쪽 그림을 골라요",
                [item[0] for item in treasure_pictures],
                key="half_treasure_choice",
            )
            submitted = st.form_submit_button("보물 찾기!", type="primary")
        if submitted:
            submit_answer(
                set(selected) == {"피자", "오렌지"},
                "보물 찾기 성공! 피자는 2/4, 오렌지는 3/6이에요. 조각 수는 달라도 둘 다 반이에요! 🎉",
                "전체 조각을 똑같이 나눴는지 살펴보고, 그중 절반이 색칠된 그림을 찾아봐요.",
            )
        show_help_choices(
            "0_2",
            "색칠된 조각 수와 전체 조각 수를 각각 세어 보고, 반씩 색칠된 그림을 찾아봐요.",
            "피자 2/4와 오렌지 3/6이 보물이에요. 둘 다 전체의 반이에요!",
        )
    else:
        question = questions[question_index]
        st.subheader("색칠한 조각은 몇 개일까요?")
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
                "위 숫자는 색칠한 조각 수, 아래 숫자는 전체 조각 수예요. 그림을 다시 세어 보세요.",
            )
        show_help_choices(
            f"0_{question_index}",
            "위 숫자는 색칠한 조각 수, 아래 숫자는 전체 조각 수예요.",
            f"그림에 맞는 분수는 {question['answer']}예요.",
        )

elif lesson_index == 1:
    challenges = [
        ("초콜릿", 6, 3, "tiles", "🍫"),
        ("쿠키", 4, 1, "cookie", "🍪"),
        ("피자", 8, 5, "pizza", "🍕"),
    ]
    name, parts, target, kind, emoji = challenges[question_index]
    st.subheader(f"{name}를 {parts}개 조각으로 나눴어요.")
    st.write(f"도전! {target}조각을 색칠해 보세요. 아래 숫자를 한 번 누르면 그만큼 칠해져요.")
    count_key = f"paint_count_{question_index}"
    st.session_state.setdefault(count_key, 0)
    for row_start in range(0, parts, 4):
        row = st.columns(min(4, parts - row_start))
        for offset, col in enumerate(row):
            count = row_start + offset + 1
            with col:
                if st.button(
                    f"{count}개",
                    type="primary" if st.session_state[count_key] == count else "secondary",
                    key=f"paint_count_choice_{question_index}_{count}",
                ):
                    st.session_state[count_key] = count
                    st.rerun()
    colored = st.session_state[count_key]
    show_scene(name, parts, colored, kind, emoji)
    if colored:
        st.markdown(
            '<div class="lesson-card">위 숫자에는 색칠한 조각 수를, '
            "아래 숫자에는 전체 조각 수를 써요. 그림에 맞는 분수를 골라 보세요.</div>",
            unsafe_allow_html=True,
        )
        answer_choices = fraction_choices(colored, parts, question_index)
        with st.form(f"paint_fraction_form_{question_index}_{colored}"):
            answer = st.radio(
                "어떤 분수가 그림과 맞을까요?",
                answer_choices,
                horizontal=True,
                key=f"paint_fraction_{question_index}_{colored}",
            )
            submitted = st.form_submit_button("내 답 확인", type="primary")
        if submitted:
            is_correct = answer == f"{colored}/{parts}" and colored == target
            if answer == f"{colored}/{parts}" and colored != target:
                hint = (
                    f"분수는 {colored}/{parts}가 맞아요. 이번에는 {target}조각을 "
                    "색칠하는 도전이에요. 숫자를 골라 그림을 바꿔 보세요."
                )
            else:
                hint = (
                    f"이 그림은 {colored}/{parts}예요. 위 숫자는 색칠한 조각 수, "
                    "아래 숫자는 전체 조각 수예요."
                )
            submit_answer(
                is_correct,
                f"맞았어요! {colored}/{parts}는 {parts}조각 중 {colored}조각을 색칠한 모습이에요.",
                hint,
            )
    else:
        st.info("먼저 위에서 색칠할 조각 수를 골라 보세요.")
    show_help_choices(
        f"1_{question_index}",
        f"색칠한 조각은 {target}개, 전체 조각은 {parts}개예요.",
        f"정답은 {target}/{parts}예요.",
    )

elif lesson_index == 2:
    if question_index == 1:
        fraction_cards = ["3/4", "1/4", "2/4"]
        st.subheader("🚂 분수 기차를 작은 것부터 출발시켜요!")
        st.caption("뒤죽박죽 놓인 분수 카드를 작은 순서대로 줄 세워요.")
        train_html = (
            '<div class="fraction-train"><span class="train-engine">🚂</span>'
            + "".join(f'<span class="train-card">{item}</span>' for item in fraction_cards)
            + "</div>"
        )
        st.markdown(train_html, unsafe_allow_html=True)
        positions = ["가장 작은 분수", "그다음 분수", "가장 큰 분수"]
        selected_order = []
        with st.form(f"fraction_train_form_{question_index}"):
            for index, position in enumerate(positions):
                selected_order.append(
                    st.selectbox(
                        position,
                        ["골라요", *fraction_cards],
                        key=f"train_position_{index}",
                    )
                )
            submitted = st.form_submit_button("기차 출발!", type="primary")
        if submitted:
            submit_answer(
                selected_order == ["1/4", "2/4", "3/4"],
                "칙칙폭폭! 잘했어요. 1/4, 2/4, 3/4 순서로 점점 커져요! 🚂",
                "모두 네 조각으로 나뉘어 있어요. 색칠한 조각이 적은 분수가 더 작아요.",
            )
        show_help_choices(
            f"2_{question_index}",
            "모두 네 조각으로 나뉘어 있어요. 색칠한 조각이 적은 분수가 더 작아요.",
            "정답은 1/4, 2/4, 3/4 순서예요.",
        )
    else:
        comparisons = [
            (("피자 A", 2, 1, "pizza", "🍕"), ("피자 B", 3, 2, "pizza", "🍕"), "오른쪽"),
            (("초콜릿 A", 4, 3, "tiles", "🍫"), ("초콜릿 B", 4, 2, "tiles", "🍫"), "왼쪽"),
            (("파이 A", 6, 3, "pie", "🥧"), ("파이 B", 4, 2, "pie", "🥧"), "같아요"),
        ]
        left, right, correct_answer = comparisons[question_index]
        st.subheader("그림 옆 분수도 보면서, 색칠한 부분이 더 많은 쪽을 찾아봐요.")
        left_col, right_col = st.columns(2)
        with left_col:
            show_scene(*left, show_fraction=True)
        with right_col:
            show_scene(*right, show_fraction=True)
        with st.form(f"lesson_2_question_{question_index}"):
            answer = st.radio(
                "어느 쪽이 더 큰가요?",
                ["왼쪽", "오른쪽", "같아요"],
                horizontal=True,
                key=f"answer_2_{question_index}",
            )
            submitted = st.form_submit_button("정답 확인", type="primary")
        if submitted:
            left_fraction = left[2] / left[1]
            right_fraction = right[2] / right[1]
            explanation = (
                "두 그림에서 색칠한 크기가 같아요."
                if left_fraction == right_fraction
                else f"왼쪽은 {left[2]}/{left[1]}, 오른쪽은 {right[2]}/{right[1]}예요."
            )
            submit_answer(
                answer == correct_answer,
                f"정답이에요! {explanation}",
                "조각 수만 보지 말고, 전체에서 색칠한 곳이 얼마나 되는지 비교해 보세요.",
            )
        if left[2] / left[1] == right[2] / right[1]:
            comparison_hint = "두 그림에서 색칠한 조각 수와 전체 조각 수를 살펴봐요."
            comparison_answer = "두 그림에서 색칠한 크기가 같아요."
        else:
            comparison_hint = "그림 옆 분수를 보고 색칠된 조각의 크기를 비교해 봐요."
            comparison_answer = (
                f"{correct_answer}이 더 커요. 왼쪽은 {left[2]}/{left[1]}, "
                f"오른쪽은 {right[2]}/{right[1]}예요."
            )
        show_help_choices(
            f"2_{question_index}",
            comparison_hint,
            comparison_answer,
        )

elif lesson_index == 3:
    questions = [
        ("초콜릿", 6, 4, "tiles", "🍫"),
        ("피자", 8, 5, "pizza", "🍕"),
        ("딸기 바구니", 5, 3, "objects", "🍓"),
    ]
    if question_index == 1:
        matching_items = [
            ("피자", 4, 2, "pizza", "🍕", "1/2"),
            ("초콜릿", 6, 2, "tiles", "🍫", "2/6"),
            ("딸기", 5, 3, "objects", "🍓", "3/5"),
        ]
        fraction_options = ["1/2", "2/6", "3/5"]
        st.subheader("그림과 분수를 선으로 이어 보세요!")
        st.caption("분수 카드를 마우스나 손가락으로 끌어 그림 위에 놓아요.")
        component_items = [
            {
                "name": name,
                "visual": scene_html(name, parts, colored, kind, emoji),
            }
            for name, parts, colored, kind, emoji, _ in matching_items
        ]
        saved_key = f"fraction_matches_{question_index}"
        empty_matches = [""] * len(matching_items)
        saved_matches = st.session_state.get(saved_key, empty_matches)
        selected_fractions = fraction_drag_match(
            items=component_items,
            tokens=fraction_options,
            saved=saved_matches,
            key=f"fraction_drag_match_{question_index}",
            default=empty_matches,
        )
        if not isinstance(selected_fractions, list) or len(selected_fractions) != len(
            matching_items
        ):
            selected_fractions = saved_matches
        st.session_state[saved_key] = selected_fractions
        if st.button("선 잇기 확인", type="primary", key=f"check_matches_{question_index}"):
            correct_fractions = [item[5] for item in matching_items]
            submit_answer(
                selected_fractions == correct_fractions,
                "세 그림을 모두 잘 이었어요! 색칠한 조각 수와 전체 조각 수를 잘 찾았네요.",
                "색칠한 조각 수는 위 숫자, 전체 조각 수는 아래 숫자예요. 그림을 다시 세어 보세요.",
            )
        answer_explanation = (
            "정답은 피자 - 1/2, 초콜릿 - 2/6, 딸기 - 3/5예요."
        )
    elif question_index == 2:
        st.subheader("🧺 소풍 피자 이야기")
        st.markdown(
            '<div class="story-card">민수는 피자를 8조각으로 나눴어요. '
            '친구들과 5조각을 먹었어요.<br><b>먹은 피자는 한 판의 얼마일까요?</b></div>',
            unsafe_allow_html=True,
        )
        show_scene("소풍 피자", 8, 5, "pizza", "🍕")
        with st.form("picnic_story_form"):
            answer = st.radio(
                "이야기에 맞는 분수를 골라요.",
                ["5/8", "3/8", "5/5", "8/5"],
                key="picnic_story_answer",
            )
            submitted = st.form_submit_button("답 확인", type="primary")
        if submitted:
            submit_answer(
                answer == "5/8",
                "정답이에요! 8조각 중 5조각을 먹었으니 5/8이에요.",
                "먹은 피자 조각은 5개이고, 한 판은 모두 8조각이에요.",
            )
        answer_explanation = (
            "정답은 5/8이에요. 8조각 중 5조각을 먹었어요."
        )
    else:
        name, parts, colored, kind, emoji = questions[question_index]
        st.subheader(f"{name}에서 색칠한 부분을 분수로 나타내 보세요.")
        show_scene(name, parts, colored, kind, emoji)
        with st.form(f"lesson_3_question_{question_index}"):
            numerator = st.number_input(
                "색칠한 조각 수",
                0,
                parts,
                0,
                key=f"numerator_{question_index}",
            )
            denominator = st.number_input(
                "전체 조각 수",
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
                "색칠한 조각과 전체 조각을 하나씩 세어 보세요.",
            )
        answer_explanation = (
            f"정답은 {colored}/{parts}예요. 위 숫자는 색칠한 조각 {colored}개, "
            f"아래 숫자는 전체 조각 {parts}개예요."
        )
    if question_index == 1:
        help_hint = "색칠한 조각 수는 위 숫자, 전체 조각 수는 아래 숫자예요."
    elif question_index == 2:
        help_hint = "먹은 조각 수는 몇 개일까요? 피자 한 판은 모두 몇 조각일까요?"
    else:
        help_hint = "색칠한 조각과 전체 조각을 각각 세어 보세요."
    show_help_choices(
        f"3_{question_index}",
        help_hint,
        answer_explanation,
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
