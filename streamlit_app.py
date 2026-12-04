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
    .flower-preview, .garden-slot { display: grid; place-items: center; }
    .flower-preview { min-height: 88px; }
    .garden-slot { min-height: 128px; }
    .flower-preview svg, .garden-slot svg { width: 68px; height: 82px; }
    .garden-slot {
        position: relative; overflow: hidden;
        border: 3px solid #65452f; border-radius: 10px;
        background:
            radial-gradient(ellipse at 50% 72%, #36251a 0 5px, transparent 6px),
            repeating-linear-gradient(168deg, transparent 0 12px, #93613f 13px 15px, transparent 16px 25px),
            linear-gradient(180deg, #d9e8c4 0 55%, #729b53 55% 62%, #815436 62% 100%);
        box-shadow: inset 0 2px 5px #fff8, 0 3px 0 #68482f;
        color: #385139; font-weight: 800;
    }
    .garden-slot::before {
        content: ""; position: absolute; z-index: 1;
        top: 59%; left: 0; right: 0; height: 4px;
        background: #5d8245; box-shadow: 0 2px 3px #344c3044;
    }
    .garden-slot .cell-number {
        position: absolute; z-index: 2; top: 3px; right: 6px;
        color: #385139; font-size: .8rem;
    }
    .garden-slot .seed-hole {
        position: absolute; z-index: 2; top: 67%;
        width: 16px; height: 7px; border-radius: 50%;
        background: #3b291d; box-shadow: 0 1px 2px #24170f;
    }
    .garden-slot .growing-plant {
        position: absolute; z-index: 2; bottom: 3px;
        display: grid; place-items: end center;
        animation: flower-emerge .75s cubic-bezier(.2,.8,.25,1) both;
        transform-origin: center bottom;
    }
    .garden-slot .growing-plant svg {
        width: 64px; height: 78px; transform: translateY(-18px);
    }
    @keyframes flower-emerge {
        from { opacity: 0; transform: translateY(22px) scale(.25); }
        to { opacity: 1; transform: translateY(0) scale(1); }
    }
    @media (prefers-reduced-motion: reduce) {
        .garden-slot .growing-plant { animation: none; }
    }
    .garden-slot.planted {
        border-color: #8d6848;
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
    .treasure-card {
        min-width: 0; height: 100%; overflow: hidden;
        padding: .35rem .25rem; border: 1px solid #d5e4c9;
        border-radius: 12px; background: #fffdf6;
    }
    .treasure-card .scene { width: 100%; padding: .35rem .15rem; }
    .treasure-card .scene > div { width: 100%; min-width: 0; }
    .treasure-card .scene-caption {
        display: grid; place-items: center; min-height: 2.4rem;
        margin: .2rem .15rem .4rem; text-align: center;
        font-size: .88rem; line-height: 1.35;
    }
    .treasure-card .garden-bed-image {
        width: min(100%, 150px);
    }
    .treasure-card .tiles {
        width: min(100%, 160px); gap: 2px; padding: 4px;
    }
    .treasure-card .tile { min-height: 28px; border-width: 2px; }
    .treasure-card .objects { gap: 4px; }
    .treasure-card .object {
        width: 40px; height: 40px; border-radius: 10px; font-size: 1.4rem;
    }
    .treasure-card .color-guide {
        gap: .25rem; margin-top: .4rem; font-size: .7rem;
    }
    .treasure-card .color-note { gap: .2rem; padding: .2rem .3rem; border-width: 1px; border-radius: 8px; }
    .treasure-card .color-dot { width: 13px; height: 13px; border-width: 1px; }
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
    .garden-scoreboard {
        display: flex; align-items: center; justify-content: space-between;
        flex-wrap: wrap; gap: .6rem; padding: .55rem .85rem; margin: .35rem 0 .75rem;
        border: 1px solid #d5e4c9; border-left: 5px solid #8a6245;
        border-radius: 10px; background: linear-gradient(90deg, #fff8df, #f2f7e8);
        color: #35553c; font-weight: 700;
    }
    .garden-scoreboard strong { color: #39734d; font-size: 1.15rem; }
    .next-gift { color: #6a754c; font-size: .82rem; }
    .fairy-feedback {
        display: flex; align-items: center; gap: .7rem;
        flex-wrap: wrap;
        padding: .8rem 1rem; margin: .55rem 0;
        border: 2px solid #e4d18c; border-radius: 12px;
        background: linear-gradient(110deg, #fff7d9, #f5f8e9 65%, #fbe5e8);
        color: #38543b; animation: fairy-arrive .45s ease-out both;
    }
    .fairy-guide {
        display: flex; align-items: center; gap: .65rem;
        min-height: 54px; padding: .5rem .85rem; margin: .35rem 0 .75rem;
        border-left: 4px solid #dfc35d; border-radius: 0 12px 12px 0;
        background: linear-gradient(100deg, #fff8df, #f3f8e9 72%, #f9e6e9);
        color: #38543b; line-height: 1.4;
        animation: fairy-guide-enter .55s cubic-bezier(.2,.8,.25,1) both;
    }
    .fairy-guide-icon { flex: 0 0 auto; font-size: 1.75rem; animation: fairy-hover 1.4s ease-in-out infinite; }
    .fairy-sparkle { flex: 0 0 auto; color: #c19a35; font-size: 1.25rem; animation: fairy-twinkle 1s ease-in-out infinite alternate; }
    @keyframes fairy-guide-enter {
        from { opacity: 0; transform: translateX(-12px) scale(.98); }
        to { opacity: 1; transform: translateX(0) scale(1); }
    }
    @keyframes fairy-twinkle {
        from { opacity: .35; transform: scale(.75) rotate(-12deg); }
        to { opacity: 1; transform: scale(1.15) rotate(12deg); }
    }
    .fairy-avatar { font-size: 2rem; animation: fairy-hover 1.4s ease-in-out infinite; }
    .fairy-copy { flex: 1; line-height: 1.45; }
    .fairy-points { color: #6d622e; font-weight: 900; white-space: nowrap; }
    .reward-pop {
        padding: .3rem .55rem; border: 1px solid #e4d18c;
        border-radius: 9px; background: #fff8df; color: #6d622e;
        font-size: .88rem; font-weight: 800;
    }
    .reward-shelf {
        margin: .75rem 0 1rem; padding: .85rem 1rem;
        border-top: 2px solid #d5e4c9; border-bottom: 2px solid #d5e4c9;
        color: #38543b;
    }
    .reward-preview { margin: .7rem 0 1rem; padding: .8rem 0; border-top: 2px solid #d5e4c9; border-bottom: 2px solid #d5e4c9; }
    .reward-preview-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(135px, 1fr)); gap: .45rem; margin-top: .55rem; }
    .reward-preview-item { display: grid; grid-template-columns: 2rem 1fr; align-items: center; gap: .1rem .45rem; padding: .45rem; border-radius: 8px; background: #f5faef; }
    .reward-preview-item > span { grid-row: span 2; font-size: 1.5rem; text-align: center; }
    .reward-preview-item small { color: #6a754c; }
    .reward-items { display: flex; flex-wrap: wrap; gap: .45rem; margin-top: .55rem; }
    .reward-item {
        display: inline-flex; align-items: center; gap: .35rem;
        padding: .4rem .6rem; border: 1px solid #d5e4c9;
        border-radius: 8px; background: #f5faef; font-weight: 700;
    }
    .garden-showcase {
        margin: .65rem 0 1rem; padding: .85rem 1rem;
        border: 2px solid #d2dfc1; border-radius: 12px;
        background: linear-gradient(180deg, #e4f1d9 0 58%, #b4cf91 58% 66%, #866047 66% 100%);
        text-align: center; color: #38543b;
    }
    .garden-showcase-items { min-height: 3rem; font-size: 1.9rem; }
    .garden-showcase-flowers { padding-top: .6rem; font-size: 1.65rem; }
    @keyframes fairy-arrive {
        from { opacity: 0; transform: translateY(10px) scale(.96); }
        to { opacity: 1; transform: translateY(0) scale(1); }
    }
    @keyframes fairy-hover {
        50% { transform: translateY(-4px) rotate(-5deg); }
    }
    @media (prefers-reduced-motion: reduce) {
        .fairy-avatar, .fairy-feedback, .fairy-guide,
        .fairy-guide-icon, .fairy-sparkle { animation: none; }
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


def flower_svg(
    petals: int, colored: int, petal_color: str, center_color: str
) -> str:
    center = 48
    radius = 23
    blossoms = []
    for index in range(petals):
        angle = index * math.tau / petals
        petal_x = center + radius * math.cos(angle)
        petal_y = center + radius * math.sin(angle)
        color = petal_color if index < colored else "#f2ead8"
        blossoms.append(
            f'<ellipse cx="{petal_x:.2f}" cy="{petal_y:.2f}" '
            f'rx="9" ry="13" fill="{color}" stroke="#9b7180" stroke-width="1" '
            f'transform="rotate({math.degrees(angle):.1f} {petal_x:.2f} {petal_y:.2f})"/>'
        )
    return (
        f'<svg class="garden-bed-image" viewBox="0 0 96 116" role="img" '
        f'aria-label="꽃잎 {petals}개 중 {colored}개가 색칠된 꽃">'
        '<path d="M48 56v49" fill="none" stroke="#47744a" stroke-width="5"/>'
        '<path d="M47 83c-15-15-24-5-17 2 6 6 14 5 18 2m1 9c13-14 23-6 17 1-5 6-12 5-17 2" '
        'fill="#83ad65" stroke="#47744a" stroke-width="2"/>'
        + "".join(blossoms)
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
        "그림 보고 분수 고르기",
        "꽃을 만들고 분수 연결하기",
        "땅을 나누어 꽃 심기",
        "마지막 정원 미션",
    "나만의 정원 완성",
]
lesson_titles = journey_titles[1:4]
lesson_count = len(lesson_titles)
questions_per_lesson = 2
reward_tiers = [
    {"points": 20, "name": "반짝 씨앗 주머니", "icon": "🌱"},
    {"points": 45, "name": "마법 물뿌리개", "icon": "💧"},
    {"points": 70, "name": "요정의 작은 집", "icon": "🏡"},
    {"points": 85, "name": "황금 정원 배지", "icon": "🏅"},
]
if "lesson_index" not in st.session_state:
    st.session_state.lesson_index = 0
if "garden_started" not in st.session_state:
    st.session_state.garden_started = False
if "question_index" not in st.session_state:
    st.session_state.question_index = 0
elif st.session_state.question_index >= questions_per_lesson:
    st.session_state.question_index = questions_per_lesson - 1
    st.session_state.feedback = None
    st.session_state.help_state = None
if "score" not in st.session_state:
    st.session_state.score = 0
if "unlocked_rewards" not in st.session_state:
    st.session_state.unlocked_rewards = [
        reward["name"]
        for reward in reward_tiers
        if st.session_state.score >= reward["points"]
    ]
if "last_reward" not in st.session_state:
    st.session_state.last_reward = None
if "garden_display_items" not in st.session_state:
    st.session_state.garden_display_items = []
if "correct_streak" not in st.session_state:
    st.session_state.correct_streak = 0
if "last_points" not in st.session_state:
    st.session_state.last_points = 0
if "feedback" not in st.session_state:
    st.session_state.feedback = None
if "help_state" not in st.session_state:
    st.session_state.help_state = None

lesson_index = st.session_state.lesson_index
question_index = st.session_state.question_index
if not st.session_state.garden_started:
    st.progress(0.0, text="1단계 · 마법의 정원 입장")
elif lesson_index < lesson_count:
    current_stage = lesson_index + 2
    if lesson_index == lesson_count - 1 and question_index == 1:
        current_stage = 5
    st.progress(
        (lesson_index * questions_per_lesson + question_index + 1) / 6,
        text=f"{current_stage}단계 · 문제 {question_index + 1}/{questions_per_lesson}",
    )
else:
    st.progress(1.0, text="6단계 · 나만의 정원 완성!")

next_reward = next(
    (reward for reward in reward_tiers if reward["name"] not in st.session_state.unlocked_rewards),
    None,
)
gift_status = (
    f'{next_reward["icon"]} 다음 선물 {next_reward["points"]}점 · {st.session_state.score}/{next_reward["points"]}점'
    if next_reward
    else "🎁 모든 정원 선물을 모았어요!"
)
st.markdown(
    '<div class="garden-scoreboard">'
    f'<span>✨ 정원 점수</span><strong>{st.session_state.score}점</strong>'
    f'<span>🌟 연속 정답 {st.session_state.correct_streak}</span>'
    f'<span class="next-gift">{gift_status}</span></div>',
    unsafe_allow_html=True,
)

if not st.session_state.garden_started:
    fairy_message = "어서 와! 이름을 알려주면 함께 마법의 정원을 가꿔 보자."
    fairy_page = "entrance"
elif lesson_index == 0 and question_index == 0:
    fairy_message = "색칠된 꽃잎과 전체 꽃잎을 세어 분수를 찾아보자."
    fairy_page = "observe-flowerbed"
elif lesson_index == 0:
    fairy_message = "마법 안경으로 꽃밭의 절반을 찾아볼 시간이야!"
    fairy_page = "find-half"
elif lesson_index == 1 and question_index == 0:
    fairy_message = "꽃잎을 골라 색칠하고, 꽃의 분수 주문을 완성해 보자."
    fairy_page = "draw-flower"
elif lesson_index == 1:
    fairy_message = "분수 씨앗 카드를 알맞은 꽃 그림에 연결해 줘!"
    fairy_page = "match-flowers"
elif lesson_index == 2 and question_index == 0:
    fairy_message = "땅을 똑같은 칸으로 나누고 절반만큼 꽃을 심어 보자."
    fairy_page = "plant-half"
elif lesson_index == 2:
    fairy_message = "이번엔 땅의 3/4에 꽃을 피워 보자. 반짝 마법!"
    fairy_page = "plant-three-quarters"
else:
    fairy_message = "정원의 모든 꽃이 피었어! 정말 멋지다."
    fairy_page = "garden-complete"
st.markdown(
    f'<div class="fairy-guide" data-page="{fairy_page}">'
    f'<span class="fairy-guide-icon">🧚</span>'
    f'<span><b>정원 요정</b><br>{html.escape(fairy_message)}</span>'
    '<span class="fairy-sparkle">✦</span></div>',
    unsafe_allow_html=True,
)

if st.session_state.feedback:
    message, status = st.session_state.feedback
    if status == "success":
        st.markdown(
            '<div class="fairy-feedback"><span class="fairy-avatar">🧚</span>'
            f'<span class="fairy-copy"><b>정원 요정</b><br>{html.escape(message)}</span>'
            f'<span class="fairy-points">+{st.session_state.last_points}점</span>'
            + (
                f'<span class="reward-pop">🎁 {st.session_state.last_reward["icon"]} '
                f'{html.escape(st.session_state.last_reward["name"])} 해금!</span>'
                if st.session_state.last_reward
                else ""
            )
            + "</div>",
            unsafe_allow_html=True,
        )
    else:
        {"warning": st.warning, "info": st.info}[status](message)


def advance_question() -> None:
    if st.session_state.question_index + 1 == questions_per_lesson:
        st.session_state.lesson_index += 1
        st.session_state.question_index = 0
    else:
        st.session_state.question_index += 1


def submit_answer(is_correct: bool, correct_message: str, hint: str) -> None:
    st.session_state.help_state = None
    if is_correct:
        st.session_state.correct_streak += 1
        points = 10 + (5 if st.session_state.correct_streak >= 2 else 0)
        previous_score = st.session_state.score
        st.session_state.score += points
        st.session_state.last_points = points
        newly_unlocked = [
            reward
            for reward in reward_tiers
            if previous_score < reward["points"] <= st.session_state.score
            and reward["name"] not in st.session_state.unlocked_rewards
        ]
        st.session_state.unlocked_rewards.extend(
            reward["name"] for reward in newly_unlocked
        )
        st.session_state.last_reward = newly_unlocked[0] if newly_unlocked else None
        st.session_state.feedback = (correct_message, "success")
        advance_question()
    else:
        st.session_state.correct_streak = 0
        st.session_state.last_points = 0
        st.session_state.last_reward = None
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
        '<p>그림 관찰, 꽃 만들기, 땅 나누기 세 가지 미션을 두 번씩 즐겨요.</p></div>',
        unsafe_allow_html=True,
    )
    reward_preview = "".join(
        f'<div class="reward-preview-item"><span>{reward["icon"]}</span>'
        f'<b>{html.escape(reward["name"])}</b>'
        f'<small>{reward["points"]}점부터</small></div>'
        for reward in reward_tiers
    )
    st.markdown(
        '<div class="reward-preview"><b>점수를 모아 정원 선물을 받아요</b>'
        '<div class="reward-preview-grid">'
        f'{reward_preview}</div></div>',
        unsafe_allow_html=True,
    )
    if st.button("정원에 들어가기", type="primary", use_container_width=True):
        st.session_state.garden_started = True
        st.rerun()
elif lesson_index < lesson_count:
    stage_title = lesson_titles[lesson_index]
    stage_number = lesson_index + 2
    if lesson_index == lesson_count - 1 and question_index == 1:
        stage_title = journey_titles[4]
        stage_number = 5
    st.caption(f"{stage_number}단계 · {stage_title}")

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
    if question_index == 1:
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
            "0_1",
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
    if question_index == 0:
        parts, target = 6, 3
        st.subheader("꽃잎을 색칠해 분수 꽃을 그려요")
        st.write("꽃잎 6개 중 3개를 색칠해 보세요. 완성한 꽃을 나타내는 분수도 골라요.")
        design_col, color_col = st.columns(2)
        with design_col:
            colored = st.slider(
                "색칠할 꽃잎 수", 1, parts, target, key="draw_flower_petals"
            )
        with color_col:
            petal_color = st.color_picker(
                "꽃잎 색", "#e87594", key="draw_flower_color"
            )
        st.markdown(
            f'<div class="flower-preview">'
            f'{flower_svg(parts, colored, petal_color, "#edc85a")}</div>',
            unsafe_allow_html=True,
        )
        with st.form("draw_flower_fraction_form"):
            answer = st.radio(
                "이 꽃의 분수는 무엇인가요?",
                fraction_choices(colored, parts, question_index),
                horizontal=True,
                key="draw_flower_fraction",
            )
            submitted = st.form_submit_button("분수 카드 고르기", type="primary")
        if submitted:
            submit_answer(
                answer == f"{colored}/{parts}" and colored == target,
                f"정답이에요! 꽃잎 {parts}개 중 {colored}개를 색칠해 {colored}/{parts}를 만들었어요.",
                f"지금 꽃은 {colored}/{parts}예요. 이번 미션은 3/6을 나타내는 꽃을 그리는 거예요.",
            )
        show_help_choices(
            "1_0",
            "색칠한 꽃잎은 분수의 위 숫자, 전체 꽃잎은 아래 숫자예요.",
            "꽃잎 6개 중 3개를 색칠했으니 정답은 3/6이에요.",
        )
    else:
        matching_items = [
            ("벚꽃", 6, 3, "#e87594", "3/6"),
            ("별꽃", 8, 2, "#e6b94f", "2/8"),
            ("바람꽃", 5, 2, "#9b83c6", "2/5"),
        ]
        fraction_options = ["3/6", "2/8", "2/5"]
        st.subheader("꽃 그림과 분수 카드를 이어요")
        st.write("꽃잎이 색칠된 모습을 보고 알맞은 분수 씨앗 카드를 연결하세요.")
        component_items = [
            {
                "name": name,
                "visual": flower_svg(parts, colored, color, "#edc85a"),
            }
            for name, parts, colored, color, _ in matching_items
        ]
        saved_key = "flower_fraction_matches"
        empty_matches = [""] * len(matching_items)
        saved_matches = st.session_state.get(saved_key, empty_matches)
        selected_fractions = fraction_drag_match(
            items=component_items,
            tokens=fraction_options,
            saved=saved_matches,
            key="flower_fraction_match_board",
            default=empty_matches,
        )
        if not isinstance(selected_fractions, list) or len(selected_fractions) != len(
            matching_items
        ):
            selected_fractions = saved_matches
        st.session_state[saved_key] = selected_fractions
        if st.button("꽃 카드 확인", type="primary", key="check_flower_matches"):
            correct_fractions = [item[4] for item in matching_items]
            submit_answer(
                selected_fractions == correct_fractions,
                "세 꽃에 알맞은 분수를 모두 연결했어요! 꽃잎 수를 잘 세었네요.",
                "색칠된 꽃잎은 분수의 위, 전체 꽃잎은 아래 숫자에 놓아 보세요.",
            )
        show_help_choices(
            "1_1",
            "꽃잎 중 색칠된 개수와 전체 개수를 세어 보세요.",
            "정답은 벚꽃 3/6, 별꽃 2/8, 바람꽃 2/5예요.",
        )

elif lesson_index == 2:
    target_numerator, target_denominator = (1, 2) if question_index == 0 else (3, 4)
    division_options = [4, 6, 8] if question_index == 0 else [4, 8]
    st.subheader("땅을 나누고 꽃을 심어요")
    st.write(
        "이번 미션은 땅의 절반을 꽃으로 채우는 거예요."
        if question_index == 0
        else "이번에는 땅의 3/4을 꽃으로 채워 보세요."
    )
    parts = st.radio(
        "땅을 몇 칸으로 나눌까요?",
        division_options,
        format_func=lambda value: f"{value}칸",
        horizontal=True,
        key=f"land_parts_{question_index}",
    )
    target = parts * target_numerator // target_denominator
    seed_options = {
        "튤립": {"petals": 6, "colored": 6, "petal_color": "#e87594", "center_color": "#edc85a"},
        "데이지": {"petals": 8, "colored": 8, "petal_color": "#fff4d6", "center_color": "#edc85a"},
        "해바라기": {"petals": 10, "colored": 10, "petal_color": "#f2bd43", "center_color": "#684321"},
    }
    seed_emojis = {"튤립": "🌷", "데이지": "🌼", "해바라기": "🌻"}
    seed_name = st.radio(
        "심을 꽃씨를 고르세요",
        list(seed_options),
        format_func=lambda name: f"{seed_emojis[name]} {name}",
        horizontal=True,
        key=f"land_seed_{question_index}",
    )
    plot_key = f"land_plants_{question_index}_{parts}"
    plants = st.session_state.setdefault(plot_key, {})
    legacy_seed_config = {
        seed_emojis[name]: config for name, config in seed_options.items()
    }
    for cell_index, planted in list(plants.items()):
        if isinstance(planted, str):
            plants[cell_index] = legacy_seed_config.get(
                planted, seed_options["튤립"]
            ).copy()
    for row_start in range(0, parts, 4):
        row = st.columns(min(4, parts - row_start))
        for offset, column in enumerate(row):
            cell_index = row_start + offset
            with column:
                planted = plants.get(cell_index, "")
                if planted:
                    st.markdown(
                        '<div class="garden-slot planted">'
                        f'<span class="cell-number">{cell_index + 1}</span>'
                        f'<div class="growing-plant">{flower_svg(**planted)}</div></div>',
                        unsafe_allow_html=True,
                    )
                else:
                    st.markdown(
                        '<div class="garden-slot empty">'
                        f'<span class="cell-number">{cell_index + 1}</span>'
                        '<span class="seed-hole"></span></div>',
                        unsafe_allow_html=True,
                    )
                if st.button(
                    "꽃 뽑기" if planted else "씨앗 심기",
                    key=f"land_cell_{question_index}_{parts}_{cell_index}",
                    help=f"{cell_index + 1}번째 땅 칸",
                    use_container_width=True,
                ):
                    if planted:
                        del plants[cell_index]
                    else:
                        plants[cell_index] = seed_options[seed_name].copy()
                    st.session_state[plot_key] = plants
                    st.rerun()

    planted_count = len(plants)
    st.caption(f"{parts}칸 중 {planted_count}칸에 꽃을 심었어요.")
    if planted_count:
        with st.form(f"land_fraction_form_{question_index}_{parts}_{planted_count}"):
            answer = st.radio(
                "완성한 땅을 나타내는 분수를 고르세요",
                fraction_choices(planted_count, parts, question_index),
                horizontal=True,
                key=f"land_fraction_{question_index}_{parts}_{planted_count}",
            )
            submitted = st.form_submit_button("내 정원 확인", type="primary")
        if submitted:
            correct_fraction = f"{planted_count}/{parts}"
            is_correct = answer == correct_fraction and planted_count == target
            hint = (
                f"분수는 {correct_fraction}가 맞지만, 이번 목표는 "
                f"{target_numerator}/{target_denominator}예요. 꽃을 옮겨 목표를 맞춰 보세요."
                if answer == correct_fraction and planted_count != target
                else "꽃이 심긴 칸은 분자의 자리, 땅 전체 칸은 분모의 자리예요."
            )
            submit_answer(
                is_correct,
                f"잘했어요! {parts}칸 중 {planted_count}칸에 꽃을 심어 {correct_fraction}을 나타냈어요.",
                hint,
            )
    else:
        st.info("땅을 나눈 뒤 꽃씨를 골라 칸에 심어 보세요.")
    show_help_choices(
        f"2_{question_index}",
        f"전체 {parts}칸 중 {target}칸에 꽃을 심으면 목표 분수 {target_numerator}/{target_denominator}가 돼요.",
        f"정답은 {target_numerator}/{target_denominator}예요.",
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
    fairy_greeting = f"{owner_name} 친구, 정말 잘했어!" if owner_name else "정말 잘했어!"
    st.markdown(f"### {completion_title}")
    st.markdown(
        '<div class="fairy-feedback"><span class="fairy-avatar">🧚</span>'
        f'<span class="fairy-copy"><b>정원 요정</b><br>{fairy_greeting} '
        '이제 다른 친구들이 활동을 마칠 때까지 정원에서 조용히 기다려 보자.</span></div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="lesson-card"><div class="scene-caption">🌷　🌼　🌻　🌹　🌱</div>'
        '<p>분수를 알아보고, 꽃밭을 직접 가꾸며 정원을 완성했어요.</p></div>',
        unsafe_allow_html=True,
    )
    unlocked_items = "".join(
        f'<span class="reward-item"><span>{reward["icon"]}</span>'
        f'<b>{html.escape(reward["name"])}</b></span>'
        for reward in reward_tiers
        if reward["name"] in st.session_state.unlocked_rewards
    )
    next_reward = next(
        (reward for reward in reward_tiers if reward["name"] not in st.session_state.unlocked_rewards),
        None,
    )
    reward_note = (
        f'<p>현재 {st.session_state.score}점이에요. 다음 선물 '
        f'{next_reward["points"] - st.session_state.score}점을 더 모으면 '
        f'{next_reward["icon"]} {html.escape(next_reward["name"])}을 받을 수 있어요.</p>'
        if next_reward
        else "<p>정원 선물을 모두 모았어요!</p>"
    )
    st.markdown(
        '<div class="reward-shelf"><b>내가 모은 정원 선물</b>'
        f'<div class="reward-items">{unlocked_items}</div>{reward_note}</div>',
        unsafe_allow_html=True,
    )
    unlocked_reward_data = [
        reward for reward in reward_tiers
        if reward["name"] in st.session_state.unlocked_rewards
    ]
    if unlocked_reward_data:
        st.markdown("**받은 선물을 정원에 직접 놓아 보세요.**")
        reward_columns = st.columns(min(4, len(unlocked_reward_data)))
        for column, reward in zip(reward_columns, unlocked_reward_data):
            placed = reward["name"] in st.session_state.garden_display_items
            with column:
                if st.button(
                    f'{reward["icon"]} ' + ("정원에서 빼기" if placed else "정원에 놓기"),
                    key=f'place_reward_{reward["points"]}',
                    use_container_width=True,
                ):
                    if placed:
                        st.session_state.garden_display_items.remove(reward["name"])
                    else:
                        st.session_state.garden_display_items.append(reward["name"])
                    st.rerun()
        placed_icons = "　".join(
            reward["icon"] for reward in unlocked_reward_data
            if reward["name"] in st.session_state.garden_display_items
        )
        st.markdown(
            '<div class="garden-showcase">'
            f'<div class="garden-showcase-items">{placed_icons or "선물을 놓아 정원을 꾸며 보세요"}</div>'
            '<div class="garden-showcase-flowers">🌷　🌼　🌻　🌹　🌱</div>'
            '</div>',
            unsafe_allow_html=True,
        )
    else:
        st.info("첫 선물을 열면 완성한 정원에 직접 놓을 수 있어요.")
    if st.button("정원 다시 가꾸기", type="primary"):
        st.session_state.lesson_index = 0
        st.session_state.question_index = 0
        st.session_state.feedback = None
        st.session_state.help_state = None
        st.session_state.garden_started = False
        st.session_state.score = 0
        st.session_state.unlocked_rewards = []
        st.session_state.last_reward = None
        st.session_state.garden_display_items = []
        st.session_state.correct_streak = 0
        st.session_state.last_points = 0
        st.rerun()
