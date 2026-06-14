# -*- coding: utf-8 -*-
"""
تطبيق "حبيبي" — هدية عيد ميلاد 💖
=====================================
تطبيق ويب عربي بالكامل (RTL) باستخدام Streamlit فقط.
تصميم عصري بأسلوب Glassmorphism وألوان رومانسية هادئة.
"""

import streamlit as st
import time
from datetime import datetime, date
import os
import random

# ====================================================================
# إعدادات الصفحة الأساسية
# ====================================================================
st.set_page_config(
    page_title="هديتي لك 💖",
    page_icon="💖",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ====================================================================
# المسارات والبيانات الأساسية (يمكنك تعديلها بكل سهولة)
# ====================================================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGES_DIR = os.path.join(BASE_DIR, "assets", "images")

# 👉 عدّل هذه القيم كما تحب
NAME = "حبيبي"  # اسم خطيبك يظهر في العنوان
RELATIONSHIP_START_DATE = date(2023, 10, 23)  # تاريخ بداية علاقتكم

PRIVATE_MESSAGE = """
حبيبي الغالي،

في هذا اليوم المميز، أردت أن أهديك شيئًا من القلب.
كل لحظة قضيتها معك كانت أجمل من التي قبلها،
وكل يوم يمر يزيدني يقينًا أنك أجمل ما حدث لي.

أنت سندي، وضحكتي، وراحة بالي.
شكرًا لأنك أنت، وشكرًا لوجودك في حياتي.

كل عام وأنت بخير يا أغلى الناس،
وكل عام ونحن أقرب لبعضنا أكثر فأكثر. 💕
"""

HEART_LETTER = """
إلى أعز إنسان في حياتي،

لا أعرف من أين أبدأ، فالكلمات تقف عاجزة أمام ما يحمله قلبي لك.
منذ اللحظة التي عرفتك فيها، تغيّر كل شيء في حياتي للأفضل.
أصبحت أرى الجمال في أبسط التفاصيل، وأصبحت أبتسم لأتفه الأسباب،
فقط لأنني أعرف أنك موجود.

أحب فيك كل شيء... طريقة حديثك، صبرك، طيبتك،
وحتى الطريقة التي تنظر بها إلي حين أتحدث عن أشياء لا تهمك،
لكنك تستمع باهتمام لأنك تحبني.

أعدك أن أكون دائمًا إلى جانبك، في الأيام الجميلة والصعبة،
أن أكون داعمًا لأحلامك، وسندًا في لحظات ضعفك،
وشريكًا في كل خطوة تخطوها في هذه الحياة.

شكرًا لأنك جزء من قصتي،
وشكرًا لأنك تجعل كل يوم يستحق أن يُعاش.

أحبك أكثر من أي وقت مضى. 💖
"""

SURPRISE_MESSAGE = "🎉 مفاجأة! أنت أجمل ما حدث لي في هذه الحياة، وكل عام وأنت أغلى من كل عام! 💍✨"

MEMORIES = [
    {
        "title": "لقاؤنا الأول",
        "description": "اللحظة التي بدأت فيها أجمل قصة في حياتي. لن أنسى تلك الابتسامة أبدًا.",
        "image": "memory1.jpg",
    },
    {
        "title": "أجمل لحظة",
        "description": "لحظة شعرت فيها أن كل شيء حولنا توقف، وبقينا أنا وأنت فقط.",
        "image": "memory2.jpg",
    },
    {
        "title": "ضحكتنا المفضلة",
        "description": "تلك الضحكة التي لا تشبهها ضحكة، والتي تجعل يومي بالكامل أجمل.",
        "image": "memory3.jpg",
    },
    {
        "title": "اليوم",
        "description": "وما زالت القصة مستمرة، وكل يوم يصبح أجمل من الذي قبله معك.",
        "image": "memory4.jpg",
    },
]

# ====================================================================
# تنسيق CSS مخصص — تصميم Glassmorphism عربي RTL
# ====================================================================
CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@300;400;500;700;900&display=swap');

/* الاتجاه العام للصفحة من اليمين لليسار */
html, body, [class*="css"]  {
    direction: rtl;
    text-align: right;
    font-family: 'Tajawal', sans-serif;
}

/* خلفية التطبيق */
.stApp {
    background: linear-gradient(135deg, #fdf2f8 0%, #f3e8ff 50%, #e0f2fe 100%);
    background-attachment: fixed;
}

/* إخفاء عناصر Streamlit الافتراضية */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* خلفيات متحركة ناعمة */
.bg-circle {
    position: fixed;
    border-radius: 50%;
    filter: blur(80px);
    opacity: 0.35;
    z-index: 0;
    pointer-events: none;
    animation: floatCircle 16s ease-in-out infinite;
}
.circle1 {
    width: 320px; height: 320px;
    background: #f9a8d4;
    top: -80px; right: -80px;
}
.circle2 {
    width: 280px; height: 280px;
    background: #c4b5fd;
    bottom: -60px; left: -60px;
    animation-delay: 4s;
}
.circle3 {
    width: 220px; height: 220px;
    background: #93c5fd;
    top: 45%; left: 8%;
    animation-delay: 8s;
}
@keyframes floatCircle {
    0%, 100% { transform: translate(0, 0) scale(1); }
    50% { transform: translate(25px, -20px) scale(1.08); }
}

/* بطاقة زجاجية (Glassmorphism) */
.glass-card {
    background: rgba(255, 255, 255, 0.55);
    border: 1px solid rgba(255, 255, 255, 0.6);
    border-radius: 22px;
    padding: 1.8rem;
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    box-shadow: 0 8px 32px rgba(180, 140, 200, 0.18);
    margin-bottom: 1.2rem;
    transition: transform 0.25s ease, box-shadow 0.25s ease;
}
.glass-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 14px 40px rgba(180, 140, 200, 0.28);
}

/* العنوان الرئيسي */
.hero-title {
    font-size: 2.6rem;
    font-weight: 900;
    text-align: center;
    background: linear-gradient(90deg, #f472b6, #a78bfa, #60a5fa);
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
    background-size: 200% auto;
    animation: gradientMove 6s ease infinite;
    margin-bottom: 0.3rem;
}
@keyframes gradientMove {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

.hero-subtitle {
    text-align: center;
    color: #6b7280;
    font-size: 1.15rem;
    font-weight: 400;
    margin-bottom: 1.5rem;
}

/* بطاقة العداد */
.counter-card {
    text-align: center;
    background: linear-gradient(135deg, rgba(244,114,182,0.18), rgba(167,139,250,0.18));
    border: 1px solid rgba(255,255,255,0.6);
    border-radius: 22px;
    padding: 2rem;
    backdrop-filter: blur(16px);
    box-shadow: 0 8px 32px rgba(180, 140, 200, 0.2);
}
.counter-number {
    font-size: 3.4rem;
    font-weight: 900;
    background: linear-gradient(90deg, #f472b6, #a78bfa);
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
}
.counter-label {
    color: #6b7280;
    font-size: 1.05rem;
    margin-top: 0.3rem;
}

/* رسالة العتبة / الرسالة الطويلة */
.letter-box {
    background: rgba(255,255,255,0.6);
    border: 1px solid rgba(255,255,255,0.7);
    border-radius: 22px;
    padding: 2rem;
    font-size: 1.15rem;
    line-height: 2.1;
    white-space: pre-wrap;
    box-shadow: 0 8px 30px rgba(180, 140, 200, 0.18);
    min-height: 200px;
}

/* أزرار مخصصة */
.stButton > button {
    background: linear-gradient(90deg, #f472b6, #a78bfa);
    color: white;
    border: none;
    border-radius: 14px;
    padding: 0.7rem 1.8rem;
    font-weight: 700;
    font-size: 1rem;
    font-family: 'Tajawal', sans-serif;
    transition: all 0.25s ease;
    box-shadow: 0 6px 20px rgba(244, 114, 182, 0.3);
    width: 100%;
}
.stButton > button:hover {
    transform: translateY(-3px) scale(1.02);
    box-shadow: 0 10px 28px rgba(167, 139, 250, 0.4);
}

/* عنوان فرعي للأقسام */
.section-title {
    font-size: 1.8rem;
    font-weight: 800;
    color: #6d28d9;
    margin-top: 1rem;
    margin-bottom: 1rem;
    text-align: right;
}

/* وصف الصورة */
.memory-caption {
    font-size: 1rem;
    color: #4b5563;
    margin-top: 0.6rem;
    line-height: 1.8;
}
.memory-title {
    font-size: 1.25rem;
    font-weight: 800;
    color: #be185d;
    margin-bottom: 0.3rem;
}

/* بطاقة المفاجأة */
.surprise-box {
    text-align: center;
    background: linear-gradient(135deg, rgba(249,168,212,0.35), rgba(196,181,253,0.35));
    border: 1px solid rgba(255,255,255,0.7);
    border-radius: 22px;
    padding: 2rem;
    font-size: 1.3rem;
    font-weight: 700;
    color: #6d28d9;
    box-shadow: 0 10px 30px rgba(180,140,200,0.25);
    animation: pop 0.5s ease;
}
@keyframes pop {
    0% { transform: scale(0.85); opacity: 0; }
    100% { transform: scale(1); opacity: 1; }
}

/* تذييل الصفحة */
.app-footer {
    text-align: center;
    color: #9ca3af;
    font-size: 0.85rem;
    margin-top: 3rem;
    padding-top: 1.5rem;
    border-top: 1px solid rgba(0,0,0,0.06);
}

/* تجاوب مع الهواتف */
@media (max-width: 768px) {
    .hero-title { font-size: 1.9rem; }
    .counter-number { font-size: 2.4rem; }
    .glass-card { padding: 1.2rem; }
}

/* شريط التبويبات */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    direction: rtl;
}
.stTabs [data-baseweb="tab"] {
    background: rgba(255,255,255,0.45);
    border-radius: 14px;
    padding: 10px 22px;
    font-weight: 700;
    color: #6d28d9;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(90deg, #f472b6, #a78bfa);
    color: white !important;
}
</style>
"""

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# دوائر خلفية متحركة
st.markdown(
    """
    <div class="bg-circle circle1"></div>
    <div class="bg-circle circle2"></div>
    <div class="bg-circle circle3"></div>
    """,
    unsafe_allow_html=True,
)

# ====================================================================
# Session State — تهيئة المتغيرات
# ====================================================================
if "show_private_message" not in st.session_state:
    st.session_state.show_private_message = False

if "surprise_revealed" not in st.session_state:
    st.session_state.surprise_revealed = False

if "letter_typed" not in st.session_state:
    st.session_state.letter_typed = False

# ====================================================================
# دالة لحساب عدد الأيام منذ بداية العلاقة
# ====================================================================
def calculate_days_together(start_date: date) -> int:
    today = date.today()
    delta = today - start_date
    return delta.days


# ====================================================================
# شريط التنقل (Tabs) — الأقسام الخمسة
# ====================================================================
tab_home, tab_memories, tab_letter, tab_counter, tab_surprise = st.tabs(
    ["🏠 الرئيسية", "📸 ذكرياتنا", "💌 رسالة من القلب", "⏳ عداد الأيام", "🎉 مفاجأة"]
)

# ====================================================================
# القسم 1: الصفحة الرئيسية
# ====================================================================
with tab_home:
    st.markdown(
        f'<div class="hero-title">عيد ميلاد سعيد يا {NAME} 💖</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="hero-subtitle">هذه هدية صغيرة من القلب... أتمنى أن تنال إعجابك ✨</div>',
        unsafe_allow_html=True,
    )

    # الصورة الرئيسية
    hero_image_path = os.path.join(IMAGES_DIR, "hero.jpg")
    if os.path.exists(hero_image_path):
        st.image(hero_image_path, use_container_width=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # رسالة ترحيب
    st.markdown(
        f"""
        <div class="glass-card" style="text-align:center;">
            <h3 style="color:#6d28d9; margin-top:0;">🎂 كل عام وأنت بخير يا {NAME}</h3>
            <p style="font-size:1.1rem; line-height:2; color:#4b5563;">
                في هذا اليوم المميز، أردت أن أصنع لك شيئًا بسيطًا لكنه نابع من قلبي بالكامل.
                هذا التطبيق يحتوي على ذكرياتنا، وكلمات أحبك سماعها منذ زمن،
                ومفاجأة صغيرة في النهاية... فلا تتسرع! 😉
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # زر لعرض رسالة خاصة
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("💌 اضغط هنا لرسالة خاصة لك", key="show_msg_btn"):
            st.session_state.show_private_message = not st.session_state.show_private_message

        if st.session_state.show_private_message:
            st.markdown(
                f"""
                <div class="letter-box" style="margin-top:1rem;">
                    {PRIVATE_MESSAGE}
                </div>
                """,
                unsafe_allow_html=True,
            )

# ====================================================================
# القسم 2: ذكرياتنا — معرض الصور
# ====================================================================
with tab_memories:
    st.markdown('<div class="section-title">📸 ذكرياتنا الجميلة</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="hero-subtitle" style="text-align:right; margin-bottom:1.5rem;">'
        "كل صورة هنا تحمل قصة... وكل قصة تزيد حبي لك 💕</div>",
        unsafe_allow_html=True,
    )

    cols = st.columns(2)
    for idx, memory in enumerate(MEMORIES):
        with cols[idx % 2]:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            img_path = os.path.join(IMAGES_DIR, memory["image"])
            if os.path.exists(img_path):
                st.image(img_path, use_container_width=True)
            st.markdown(
                f"""
                <div class="memory-title">{memory['title']}</div>
                <div class="memory-caption">{memory['description']}</div>
                """,
                unsafe_allow_html=True,
            )
            st.markdown("</div>", unsafe_allow_html=True)

# ====================================================================
# القسم 3: رسالة من القلب — تأثير الكتابة التدريجي
# ====================================================================
with tab_letter:
    st.markdown('<div class="section-title">💌 رسالة من القلب</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="hero-subtitle" style="text-align:right; margin-bottom:1.5rem;">'
        "كلمات بسيطة، لكنها تحمل كل ما في قلبي تجاهك 🌹</div>",
        unsafe_allow_html=True,
    )

    placeholder = st.empty()

    if not st.session_state.letter_typed:
        displayed_text = ""
        for char in HEART_LETTER:
            displayed_text += char
            placeholder.markdown(
                f'<div class="letter-box">{displayed_text}▌</div>',
                unsafe_allow_html=True,
            )
            time.sleep(0.01)
        placeholder.markdown(f'<div class="letter-box">{HEART_LETTER}</div>', unsafe_allow_html=True)
        st.session_state.letter_typed = True
    else:
        placeholder.markdown(f'<div class="letter-box">{HEART_LETTER}</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🔄 إعادة عرض الرسالة بتأثير الكتابة", key="replay_letter"):
            st.session_state.letter_typed = False
            st.rerun()

# ====================================================================
# القسم 4: عداد الأيام
# ====================================================================
with tab_counter:
    st.markdown('<div class="section-title">⏳ عداد أيامنا معًا</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="hero-subtitle" style="text-align:right; margin-bottom:1.5rem;">'
        "كل يوم يمر معك يُحسب، وكلها أيام لا تُنسى 💞</div>",
        unsafe_allow_html=True,
    )

    days_count = calculate_days_together(RELATIONSHIP_START_DATE)
    years = days_count // 365
    remaining_days = days_count % 365
    months = remaining_days // 30

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            f"""
            <div class="counter-card">
                <div class="counter-number">{days_count:,}</div>
                <div class="counter-label">يوم منذ بداية علاقتنا</div>
            </div>
            """.replace(",", " "),
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            f"""
            <div class="counter-card">
                <div class="counter-number">{years}</div>
                <div class="counter-label">سنة من السعادة</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col3:
        st.markdown(
            f"""
            <div class="counter-card">
                <div class="counter-number">{months}</div>
                <div class="counter-label">شهرًا إضافيًا من الحب</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        f"""
        <div class="glass-card" style="text-align:center;">
            <p style="font-size:1.05rem; color:#4b5563;">
                📅 بدأت قصتنا في
                <b>{RELATIONSHIP_START_DATE.strftime('%d/%m/%Y')}</b>،
                واليوم هو
                <b>{date.today().strftime('%d/%m/%Y')}</b>.
            </p>
            <p style="font-size:1.05rem; color:#4b5563;">
                وما زالت القصة في بدايتها فقط... وكل يوم نضيفه يصبح ذكرى جديدة. 🌙✨
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ====================================================================
# القسم 5: مفاجأة
# ====================================================================
with tab_surprise:
    st.markdown('<div class="section-title">🎉 مفاجأة لك</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="hero-subtitle" style="text-align:right; margin-bottom:1.5rem;">'
        "هل أنت مستعد؟ اضغط على الزر بالأسفل لترى المفاجأة 👇</div>",
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🎁 اضغط هنا", key="surprise_btn"):
            st.session_state.surprise_revealed = True

    if st.session_state.surprise_revealed:
        st.balloons()

        st.markdown(
            f"""
            <div class="surprise-box">
                {SURPRISE_MESSAGE}
            </div>
            """,
            unsafe_allow_html=True,
        )

        # رموز احتفالية متحركة بسيطة باستخدام HTML/CSS
        emojis = "🎊 🎉 💖 🌹 ✨ 💍 🎂 💕"
        st.markdown(
            f"""
            <div style="text-align:center; font-size:2.2rem; margin-top:1rem; animation: pop 0.6s ease;">
                {emojis}
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("<br>", unsafe_allow_html=True)
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("🔄 إعادة المفاجأة", key="reset_surprise"):
                st.session_state.surprise_revealed = False
                st.rerun()

# ====================================================================
# تذييل الصفحة
# ====================================================================
st.markdown(
    """
    <div class="app-footer">
        💜 صُنع بكل حب باستخدام Python و Streamlit، خصيصًا لك.
    </div>
    """,
    unsafe_allow_html=True,
)
