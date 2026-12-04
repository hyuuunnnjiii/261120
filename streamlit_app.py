import html
import math
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(page_title="마법의 분수 정원", page_icon="🌷", layout="centered")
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
        --text-color: #294435;
        --background-color: #f5faef;
        --secondary-background-color: #fff;
        --primary-color: #39734d;
        color: #294435;
        background:
            linear-gradient(168deg, transparent 0 77%, #e3edd4 77.2% 100%),
            linear-gradient(180deg, #e4f1d9 0 13rem, #f8f8ed 13rem 100%);
    }
    .stApp [data-testid="stMarkdownContainer"],
    .stApp [data-testid="stWidgetLabel"],
    .stApp [data-testid="stCaptionContainer"],
    .stApp [data-testid="stRadio"] label {
        color: #294435;
    }
    .stApp input,
    .stApp textarea,
    .stApp [role="combobox"] {
        color: #352b3e;
        background-color: #fff;
        color-scheme: light;
    }
    .block-container { max-width: 860px; padding-top: 1.5rem; padding-bottom: 4rem; }
    .hero {
        position: relative; overflow: hidden;
        padding: 1.5rem 1.7rem 3.7rem; border: 2px solid #fff;
        border-radius: 22px 22px 12px 12px;
        background: linear-gradient(115deg, #d9edcb 0%, #fff2cf 62%, #f9dce2 100%);
        box-shadow: 0 8px 20px #53745224; margin-bottom: 1.25rem;
    }
    .hero h1 { position: relative; z-index: 1; color: #315a3d; font-size: 2.2rem; }
    .hero p { position: relative; z-index: 1; }
    .hero p, .scene-caption { color: #4a6550; font-size: 1.05rem; }
    .hero::after {
        content: "🌷　🌼　🌻　🦋"; position: absolute; right: 1rem; bottom: .55rem;
        z-index: 1; font-size: 1.45rem;
    }
    .hero::before {
        content: ""; position: absolute; inset: auto 0 0; height: 42px;
        background:
            repeating-linear-gradient(78deg, transparent 0 12px, #668f51 13px 15px, transparent 16px 25px),
            linear-gradient(180deg, #a4c985, #8fb96d);
    }
    .lesson-card {
        background: linear-gradient(180deg, #fffdf6, #f8faef);
        border: 2px solid #d2dfc1; border-radius: 12px;
        padding: 1.25rem 1.4rem; margin: .5rem 0 1rem;
        box-shadow: 0 5px 0 #e7eddc, 0 8px 18px rgba(56, 95, 61, .08);
        color: #294435;
    }
    .scene { display: flex; justify-content: center; padding: .8rem .4rem; }
    .color-guide {
        display: flex; flex-wrap: wrap; justify-content: center;
        gap: .55rem; margin-top: .7rem; color: #3d5a43;
        font-size: .95rem; font-weight: 700;
    }
    .color-note {
        display: inline-flex; align-items: center; gap: .4rem;
        padding: .4rem .7rem; border: 2px solid #dcebd5;
        border-radius: 999px; background: #f7fbf2;
    }
    .color-dot {
        display: inline-block; width: 20px; height: 20px;
        border: 2px solid #49634a; border-radius: 50%;
    }
    .garden-bed-image {
        display: block; width: min(58vw, 230px); height: auto;
        filter: drop-shadow(0 4px 5px #0002);
    }
    .flower-preview, .garden-slot {
        display: grid; place-items: center; min-height: 88px;
    }
    .flower-preview svg, .garden-slot svg { width: 68px; height: 82px; }
    .garden-slot {
        border: 2px solid #a87b53; border-radius: 12px;
        background: linear-gradient(180deg, #edf5df 0 66%, #a97950 66% 100%);
        box-shadow: inset 0 2px 5px #fff9, 0 2px 0 #805b3d;
        color: #55714d; font-weight: 800;
    }
    .garden-slot.planted {
        border-color: #8d6848;
        background: linear-gradient(180deg, #f1f7e9 0 66%, #9a704e 66% 100%);
    }
    .tiles {
        display: grid; gap: 4px; width: min(100%, 360px);
        grid-template-columns: repeat(var(--columns), minmax(0, 1fr));
        padding: 8px; border: 5px solid #79583e; border-radius: 12px; background: #a7c581;
    }
    .tile {
        min-height: 54px; border-radius: 8px; background: #b7d394;
        border: 2px solid #7f9e5d;
        box-shadow: inset 1px 2px 3px #ffffff70, inset -2px -3px 4px #496b3c33;
    }
    .tile.filled { background: #ef8298; border-color: #bf536d; }
    .objects { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px; }
    .object {
        display: grid; place-items: center; width: 58px; height: 58px;
        border-radius: 15px; background: #e6f0d7; font-size: 2rem;
    }
    .object.filled { background: #f8d7dc; }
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
    .comparison-visual .garden-bed-image {
        width: min(29vw, 140px);
    }
    .comparison-visual .tiles {
        width: min(100%, 150px); gap: 3px; padding: 5px;
    }
    .comparison-visual .tile { min-height: 38px; border-width: 2px; }
    .comparison-fraction {
        display: flex; flex-direction: column; align-items: center;
        padding: .5rem .65rem; border: 2px solid #e6d58e;
        border-radius: 12px; background: #fff8df;
        box-shadow: 0 3px 8px #65734522; color: #294435;
    }
    .comparison-fraction small { color: #5b694c; font-weight: 700; }
    .treasure-card .garden-bed-image {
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
        background: linear-gradient(90deg, #e1efd5, #fff0d0, #f8dfe5);
        color: #294435;
    }
    .train-engine, .train-card {
        display: inline-flex; align-items: center; justify-content: center;
        min-width: 58px; min-height: 52px; border: 3px solid #fff;
        border-radius: 14px; background: #fff; font-size: 1.2rem;
        font-weight: 800; box-shadow: 0 3px 8px #405d3d22;
    }
    .train-engine { font-size: 2rem; background: #e5efd9; }
    .story-card {
        padding: 1rem 1.2rem; border: 2px solid #d7e8ca;
        border-radius: 14px; background: #f5faef;
        font-size: 1.1rem; line-height: 1.7;
    }
    [data-testid="stButton"] button, [data-testid="stFormSubmitButton"] button {
        min-height: 2.8rem; border-radius: 12px; font-weight: 700;
        transition: transform .15s ease, box-shadow .15s ease;
    }
    [data-testid="stButton"] button:hover, [data-testid="stFormSubmitButton"] button:hover {
        transform: translateY(-2px); box-shadow: 0 4px 0 #d9e6d0;
    }
    [data-testid="stProgressBar"] > div { background: #e2ead7; border-radius: 999px; padding: 3px; }
    [data-testid="stProgressBar"] > div > div {
        background: linear-gradient(90deg, #6f9c53, #e77b91, #e6c45c);
        border-radius: 999px;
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


def flower_svg(petals: int, petal_color: str, center_color: str) -> str:
    center = 48
    radius = 23
    blossom = "".join(
        f'<ellipse cx="{center + radius * math.cos(angle):.2f}" '
        f'cy="{center + radius * math.sin(angle):.2f}" rx="9" ry="13" '
        f'fill="{petal_color}" transform="rotate({math.degrees(angle):.1f} '
        f'{center + radius * math.cos(angle):.2f} '
        f'{center + radius * math.sin(angle):.2f})"/>'
        for angle in (index * math.tau / petals for index in range(petals))
    )
    return (
        '<svg viewBox="0 0 96 116" role="img" aria-label="직접 만든 꽃">'
        '<path d="M48 56v49" fill="none" stroke="#47744a" stroke-width="5"/>'
        '<path d="M47 83c-15-15-24-5-17 2 6 6 14 5 18 2m1 9c13-14 23-6 17 1-5 6-12 5-17 2" '
        'fill="#83ad65" stroke="#47744a" stroke-width="2"/>'
        + blossom
        + f'<circle cx="{center}" cy="{center}" r="10" fill="{center_color}"/>'
        '</svg>'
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
    center = 120
    radius = 106
    slices = []
    blossoms = []
    for index in range(parts):
        start_angle = -90 + index * 360 / parts
        end_angle = -90 + (index + 1) * 360 / parts
        start_x = center + radius * math.cos(math.radians(start_angle))
        start_y = center + radius * math.sin(math.radians(start_angle))
        end_x = center + radius * math.cos(math.radians(end_angle))
        end_y = center + radius * math.sin(math.radians(end_angle))
        large_arc = 1 if 360 / parts > 180 else 0
        fill = "#ef8298" if index < colored else "#b7d394"
        slices.append(
            f'<path d="M {center} {center} L {start_x:.2f} {start_y:.2f} '
            f'A {radius} {radius} 0 {large_arc} 1 {end_x:.2f} {end_y:.2f} Z" '
            f'fill="{fill}" stroke="#f5faef" stroke-width="4" '
            'stroke-linejoin="round"/>'
        )
        angle = math.radians((start_angle + end_angle) / 2)
        flower_x = center + 62 * math.cos(angle)
        flower_y = center + 62 * math.sin(angle)
        petal_color = "#c84f70" if index < colored else "#fff5cf"
        petals = "".join(
            f'<circle cx="{flower_x + 7 * math.cos(petal_angle):.2f}" '
            f'cy="{flower_y + 7 * math.sin(petal_angle):.2f}" r="5" '
            f'fill="{petal_color}"/>'
            for petal_angle in (i * math.tau / 5 for i in range(5))
        )
        blossoms.append(
            f'<line x1="{flower_x:.2f}" y1="{flower_y + 5:.2f}" '
            f'x2="{flower_x:.2f}" y2="{flower_y + 18:.2f}" '
            'stroke="#47744a" stroke-width="3" stroke-linecap="round"/>'
            + petals
            + f'<circle cx="{flower_x:.2f}" cy="{flower_y:.2f}" r="3" fill="#e6bd4b"/>'
        )

    details = (
        '<circle cx="120" cy="120" r="115" fill="#79583e"/>'
        '<circle cx="120" cy="120" r="108" fill="#9fc27a"/>'
        + "".join(slices)
        + "".join(blossoms)
        + '<circle cx="120" cy="120" r="106" fill="none" stroke="#f5faef" stroke-width="3"/>'
    )

    return (
        '<svg class="garden-bed-image" viewBox="0 0 240 240" role="img" '
        f'aria-label="원형 꽃밭 {parts}칸 중 {colored}칸 색칠">'
        f"{details}</svg>"
    )


def scene_html(
    name: str,
    parts: int,
    colored: int,
    kind: str,
    emoji: str = "🌷",
    show_fraction: bool = False,
) -> str:
    if kind == "flowerbed":
        shape = circular_scene_svg(parts, colored, kind)
        filled_color = "#ef8298"
        unfilled_color = "#b7d394"
    elif kind == "objects":
        objects = "".join(
            f'<span class="object{" filled" if index < colored else ""}">{emoji}</span>'
            for index in range(parts)
        )
        shape = f'<div class="objects" role="img" aria-label="{parts}개 중 {colored}개">{objects}</div>'
        filled_color = "#ef8298"
        unfilled_color = "#e6f0d7"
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
        filled_color = "#ef8298"
        unfilled_color = "#b7d394"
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


gardener_name = st.session_state.get("gardener_name", "").strip()
garden_title = (
        f"{html.escape(gardener_name)}의 정원 꾸미기"
        if gardener_name
        else "나만의 정원 꾸미기"
)
st.markdown(
    """
    <div class="hero">
            <h1>🌷 {garden_title}</h1>
      <p>꽃밭을 가꾸며 분수의 비밀을 찾아봐요.</p>
    </div>
        """.format(garden_title=garden_title),
    unsafe_allow_html=True,
)

journey_titles = [
    "마법의 정원 입장",
    "꽃밭의 분수 관찰",
    "막대 화단에 색칠하기",
    "두 꽃밭의 크기 비교",
    "그림에 맞는 분수 고르기",
    "나만의 정원 완성",
]
lesson_titles = journey_titles[1:5]
lesson_count = len(lesson_titles)
questions_per_lesson = 3
if "lesson_index" not in st.session_state:
    st.session_state.lesson_index = 0
if "garden_started" not in st.session_state:
    st.session_state.garden_started = False
if "question_index" not in st.session_state:
    st.session_state.question_index = 0
if "feedback" not in st.session_state:
    st.session_state.feedback = None
if "help_state" not in st.session_state:
    st.session_state.help_state = None

lesson_index = st.session_state.lesson_index
question_index = st.session_state.question_index
if not st.session_state.garden_started:
    st.progress(0.0, text="1단계 · 마법의 정원 입장")
elif lesson_index < lesson_count:
    st.progress(
        ((lesson_index + 1) * questions_per_lesson + question_index)
        / (6 * questions_per_lesson),
        text=f"{lesson_index + 2}단계 · 문제 {question_index + 1}/{questions_per_lesson}",
    )
else:
    st.progress(1.0, text="6단계 · 나만의 정원 완성!")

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


if not st.session_state.garden_started:
    st.text_input(
        "정원 주인 이름",
        key="gardener_name",
        placeholder="이름을 입력해 주세요",
        max_chars=16,
    )
    st.markdown(
        '<div class="lesson-card"><h2>정원 문이 열렸어요</h2>'
        '<p>시든 꽃밭에 마법의 물을 주고, 분수의 힘으로 꽃을 피워 주세요.</p>'
        '<p>관찰하고, 나누고, 비교하는 네 가지 정원 미션이 기다리고 있어요.</p></div>',
        unsafe_allow_html=True,
    )
    if st.button("정원에 들어가기", type="primary", use_container_width=True):
        st.session_state.garden_started = True
        st.rerun()
elif lesson_index < lesson_count:
    st.caption(f"{lesson_index + 2}단계 · {lesson_titles[lesson_index]}")

if not st.session_state.garden_started:
    pass
elif lesson_index == 0:
    questions = [
        {
            "name": "튤립 원형 화단",
            "parts": 4,
            "colored": 3,
            "kind": "flowerbed",
            "emoji": "🌷",
            "options": ["1/4", "3/4", "3/3", "4/3"],
            "answer": "3/4",
        },
        {
            "name": "새싹 모판",
            "parts": 6,
            "colored": 2,
            "kind": "tiles",
            "emoji": "🌱",
            "options": ["2/6", "4/6", "2/4", "6/2"],
            "answer": "2/6",
        },
    ]
    if question_index == 2:
        treasure_pictures = [
            ("튤립 화단", 4, 2, "flowerbed", "🌷"),
            ("새싹 모판", 6, 2, "tiles", "🌱"),
            ("해바라기 정원", 6, 3, "objects", "🌻"),
        ]
        st.subheader("반만 꽃이 핀 화단을 찾아요")
        st.write("전체의 절반만 색칠된 화단을 모두 골라 보세요.")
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
                "반만 색칠된 화단",
                [item[0] for item in treasure_pictures],
                key="half_treasure_choice",
            )
            submitted = st.form_submit_button("보물 찾기!", type="primary")
        if submitted:
            submit_answer(
                    set(selected) == {"튤립 화단", "해바라기 정원"},
                    "잘 찾았어요! 튤립 화단은 2/4, 해바라기 정원은 3/6만큼 색칠됐어요. 둘 다 절반이에요!",
                    "전체 칸을 똑같이 나눈 뒤, 그중 절반이 색칠된 화단을 찾아보세요.",
            )
        show_help_choices(
            "0_2",
            "색칠된 칸 수와 전체 칸 수를 세어 절반만 색칠된 화단을 찾아보세요.",
            "튤립 화단 2/4와 해바라기 정원 3/6이 정답이에요. 둘 다 전체의 절반이에요.",
        )
    else:
        question = questions[question_index]
        st.subheader("꽃밭에서 색칠된 칸은 몇 칸일까요?")
        show_scene(**{key: question[key] for key in ("name", "parts", "colored", "kind", "emoji")})
        with st.form(f"lesson_0_question_{question_index}"):
            answer = st.radio(
                "꽃밭을 나타내는 분수를 골라 보세요.",
                question["options"],
                key=f"answer_0_{question_index}",
            )
            submitted = st.form_submit_button("정답 확인", type="primary")
        if submitted:
            submit_answer(
                answer == question["answer"],
                f"정답이에요! 색칠된 꽃밭은 {question['answer']}예요.",
                "위 숫자는 색칠된 칸 수, 아래 숫자는 전체 칸 수예요. 꽃밭을 다시 세어 보세요.",
            )
        show_help_choices(
            f"0_{question_index}",
            "위 숫자는 색칠된 칸 수, 아래 숫자는 전체 칸 수예요.",
            f"꽃밭에 맞는 분수는 {question['answer']}예요.",
        )

elif lesson_index == 1:
    challenges = [
        ("새싹 막대 화단", 6, 3),
        ("튤립 원형 화단", 4, 1),
        ("야생화 모판", 8, 5),
    ]
    name, parts, target = challenges[question_index]
    st.subheader(f"{name}에 나만의 꽃을 심어요")
    st.write(f"꽃을 직접 만들고, 화단 {parts}칸 중 {target}칸에 심어 분수를 표현해 보세요.")

    design_col, color_col = st.columns(2)
    with design_col:
        petal_count = st.slider(
            "꽃잎 수", min_value=4, max_value=10, value=6, key=f"petal_count_{question_index}"
        )
    with color_col:
        petal_color = st.color_picker(
            "꽃잎 색", "#e87594", key=f"petal_color_{question_index}"
        )

    flower_key = f"custom_flower_{question_index}"
    flower_config = st.session_state.get(flower_key)
    if st.button("🌱 이 모양으로 꽃 만들기", type="primary", key=f"make_flower_{question_index}"):
        flower_config = {
            "petals": petal_count,
            "petal_color": petal_color,
            "center_color": "#edc85a",
        }
        st.session_state[flower_key] = flower_config
        st.rerun()

    if flower_config:
        st.markdown(
            f'<div class="flower-preview">{flower_svg(**flower_config)}</div>',
            unsafe_allow_html=True,
        )
    else:
        st.info("꽃잎 수와 색을 고른 뒤 꽃을 만들어 보세요.")

    garden_key = f"planted_flowers_{question_index}"
    planted_flowers = st.session_state.setdefault(garden_key, {})
    st.markdown("**화단 칸을 눌러 꽃을 심거나 옮겨 보세요.**")
    for row_start in range(0, parts, 4):
        row = st.columns(min(4, parts - row_start))
        for offset, col in enumerate(row):
            cell_index = row_start + offset
            with col:
                planted = planted_flowers.get(cell_index)
                if planted:
                    st.markdown(
                        f'<div class="garden-slot planted">{flower_svg(**planted)}</div>',
                        unsafe_allow_html=True,
                    )
                else:
                    st.markdown(
                        f'<div class="garden-slot">{cell_index + 1}</div>',
                        unsafe_allow_html=True,
                    )
                if st.button(
                    "꽃 뽑기" if planted else "꽃 심기",
                    key=f"plant_flower_{question_index}_{cell_index}",
                    help=f"{cell_index + 1}번째 화단 칸",
                    use_container_width=True,
                    disabled=not flower_config and not planted,
                ):
                    if planted:
                        del planted_flowers[cell_index]
                    else:
                        planted_flowers[cell_index] = flower_config.copy()
                    st.session_state[garden_key] = planted_flowers
                    st.rerun()
    colored = len(planted_flowers)
    st.caption(f"현재 {parts}칸 중 {colored}칸에 꽃이 자라고 있어요.")
    if colored:
        answer_choices = fraction_choices(colored, parts, question_index)
        with st.form(f"garden_fraction_form_{question_index}_{colored}"):
            answer = st.radio(
                "지금 만든 꽃밭을 나타내는 분수는 무엇인가요?",
                answer_choices,
                horizontal=True,
                key=f"garden_fraction_{question_index}_{colored}",
            )
            submitted = st.form_submit_button("내 꽃밭의 분수 확인", type="primary")
        if submitted:
            is_correct = answer == f"{colored}/{parts}" and colored == target
            if answer == f"{colored}/{parts}" and colored != target:
                hint = (
                    f"현재 꽃밭은 {colored}/{parts}예요. 이번 미션은 {target}칸에 "
                    "꽃을 심는 거예요. 꽃을 옮겨 목표를 맞춰 보세요."
                )
            else:
                hint = (
                    f"꽃이 심긴 칸은 {colored}칸, 화단 전체는 {parts}칸이에요. "
                    "분수의 위와 아래 숫자를 다시 살펴보세요."
                )
            submit_answer(
                is_correct,
                f"맞았어요! 직접 만든 꽃으로 {parts}칸 중 {colored}칸을 채워 {colored}/{parts}를 나타냈어요.",
                hint,
            )
    else:
        st.info("꽃을 만든 뒤 화단에 심어 분수를 만들어 보세요.")
    show_help_choices(
        f"1_{question_index}",
        f"꽃을 심을 칸은 {target}칸, 화단의 전체 칸은 {parts}칸이에요.",
        f"정답은 {target}/{parts}예요.",
    )

elif lesson_index == 2:
    comparisons = [
        (("왼쪽 튤립밭", 2, 1, "flowerbed", "🌷"), ("오른쪽 튤립밭", 3, 2, "flowerbed", "🌷"), "오른쪽"),
        (("왼쪽 새싹 모판", 4, 3, "tiles", "🌱"), ("오른쪽 새싹 모판", 4, 2, "tiles", "🌱"), "왼쪽"),
        (("장미 화단", 6, 3, "flowerbed", "🌹"), ("데이지 화단", 4, 2, "flowerbed", "🌼"), "같아요"),
    ]
    left, right, correct_answer = comparisons[question_index]
    st.subheader("두 꽃밭에서 색칠된 영역의 크기를 비교해 보세요.")
    left_col, right_col = st.columns(2)
    with left_col:
        show_scene(*left, show_fraction=True)
    with right_col:
        show_scene(*right, show_fraction=True)
    with st.form(f"lesson_2_question_{question_index}"):
        answer = st.radio(
            "어느 꽃밭의 색칠된 부분이 더 큰가요?",
            ["왼쪽", "오른쪽", "같아요"],
            horizontal=True,
            key=f"answer_2_{question_index}",
        )
        submitted = st.form_submit_button("비교 결과 확인", type="primary")
    if submitted:
        left_fraction = left[2] / left[1]
        right_fraction = right[2] / right[1]
        explanation = (
            "두 꽃밭의 색칠된 크기가 같아요."
            if left_fraction == right_fraction
            else f"왼쪽은 {left[2]}/{left[1]}, 오른쪽은 {right[2]}/{right[1]}예요."
        )
        submit_answer(
            answer == correct_answer,
            f"정답이에요! {explanation}",
            "전체 칸 수와 색칠된 칸 수를 함께 살펴보고 두 영역의 크기를 비교해 보세요.",
        )
    if left[2] / left[1] == right[2] / right[1]:
        comparison_hint = "각 꽃밭의 분수를 보고 색칠된 영역이 같은 크기인지 확인해 보세요."
        comparison_answer = "두 꽃밭의 색칠된 크기가 같아요."
    else:
        comparison_hint = "각 꽃밭의 분수를 보고 색칠된 영역의 크기를 비교해 보세요."
        comparison_answer = (
            f"{correct_answer} 꽃밭의 색칠된 영역이 더 커요. "
            f"왼쪽은 {left[2]}/{left[1]}, 오른쪽은 {right[2]}/{right[1]}예요."
        )
    show_help_choices(f"2_{question_index}", comparison_hint, comparison_answer)

elif lesson_index == 3:
    questions = [
        ("별빛 꽃밭", 6, 4, "flowerbed", "🌟"),
        ("튤립 모판", 8, 5, "tiles", "🌷"),
        ("나비 정원", 5, 3, "objects", "🦋"),
    ]
    st.subheader("마지막 정원 미션: 그림에 맞는 분수를 찾아요")
    if question_index == 1:
        matching_items = [
            ("튤립 화단", 4, 2, "flowerbed", "🌷", "2/4"),
            ("새싹 모판", 6, 2, "tiles", "🌱", "2/6"),
            ("나비 정원", 5, 3, "objects", "🦋", "3/5"),
        ]
        fraction_options = ["1/2", "2/6", "3/5"]
        st.write("분수 씨앗 카드를 알맞은 꽃밭에 끌어다 놓으세요.")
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
                "씨앗 카드를 모두 알맞은 꽃밭에 놓았어요! 분수를 정확히 찾았네요.",
                "색칠된 칸 수는 위 숫자, 전체 칸 수는 아래 숫자예요. 꽃밭을 다시 세어 보세요.",
            )
        answer_explanation = "정답은 튤립 화단 - 2/4, 새싹 모판 - 2/6, 나비 정원 - 3/5예요."
    elif question_index == 2:
        st.markdown(
            '<div class="story-card">꿀벌이 튤립 화단을 8칸으로 나누어 살펴봐요. '
            '그중 5칸에 꽃가루가 모였어요.<br><b>꽃가루가 모인 곳은 화단의 얼마일까요?</b></div>',
            unsafe_allow_html=True,
        )
        show_scene("꿀벌의 튤립 화단", 8, 5, "tiles", "🌷")
        with st.form("garden_story_form"):
            answer = st.radio(
                "그림에 맞는 분수를 골라요.",
                ["5/8", "3/8", "5/5", "8/5"],
                key="garden_story_answer",
            )
            submitted = st.form_submit_button("분수 씨앗 심기", type="primary")
        if submitted:
            submit_answer(
                answer == "5/8",
                "정답이에요! 8칸 중 5칸에 꽃가루가 모였으니 5/8이에요.",
                "꽃가루가 모인 칸은 5칸이고, 화단은 모두 8칸이에요.",
            )
        answer_explanation = "정답은 5/8이에요. 8칸 중 5칸에 꽃가루가 모였어요."
    else:
        name, parts, colored, kind, emoji = questions[question_index]
        show_scene(name, parts, colored, kind, emoji)
        with st.form(f"lesson_3_question_{question_index}"):
            answer = st.radio(
                "꽃밭에 알맞은 분수를 고르세요.",
                fraction_choices(colored, parts, question_index),
                horizontal=True,
                key=f"final_fraction_{question_index}",
            )
            submitted = st.form_submit_button("정원에 심기", type="primary")
        if submitted:
            submit_answer(
                answer == f"{colored}/{parts}",
                f"맞아요! {name}은 {colored}/{parts}만큼 색칠됐어요.",
                "색칠된 칸 수는 위 숫자, 전체 칸 수는 아래 숫자예요.",
            )
        answer_explanation = f"정답은 {colored}/{parts}예요. 색칠된 칸은 {colored}개, 전체는 {parts}칸이에요."
    if question_index == 2:
        help_hint = "꽃가루가 모인 칸은 몇 칸이고, 화단 전체는 몇 칸일까요?"
    else:
        help_hint = "색칠된 칸 수는 위 숫자, 전체 칸 수는 아래 숫자예요."
    show_help_choices(
        f"3_{question_index}",
        help_hint,
        answer_explanation,
    )

else:
    st.balloons()
    st.success("모든 미션을 마쳤어요! 정원의 꽃이 활짝 피었어요.")
    owner_name = html.escape(st.session_state.get("gardener_name", "").strip())
    completion_title = (
        f"🌸 {owner_name}의 마법의 정원 완성!"
        if owner_name
        else "🌸 나만의 마법의 정원 완성!"
    )
    st.markdown(f"### {completion_title}")
    st.markdown(
        '<div class="lesson-card"><div class="scene-caption">🌷　🌼　🌻　🌹　🌱</div>'
        '<p>분수를 알아보고, 꽃밭을 직접 가꾸며 정원을 완성했어요.</p></div>',
        unsafe_allow_html=True,
    )
    if st.button("정원 다시 가꾸기", type="primary"):
        st.session_state.lesson_index = 0
        st.session_state.question_index = 0
        st.session_state.feedback = None
        st.session_state.garden_started = False
        st.rerun()
