"""Student Performance Predictor - styled app.  Run: streamlit run app.py"""
import json
import os
import random

import joblib
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

# ---------- YOUR DETAILS (edit these) ----------
GITHUB_USER = "priyaaaxoxo"
GITHUB_URL = f"https://github.com/{GITHUB_USER}"
REPO_URL = f"{GITHUB_URL}/student-performance-predictor"
LINKEDIN_URL = ""                       # paste your LinkedIn profile link here (leave "" to hide it)
EMAIL = "priyaasmani627@gmail.com"      # set to "" to hide it
RESUME_FILE = "Resume.pdf"              # upload this file to GitHub next to app.py

st.set_page_config(page_title="Student Performance Predictor", page_icon="🎓", layout="wide")

# ---------- STYLE (pastel notebook look) ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@400;600;700&family=Poppins:wght@400;500;600&display=swap');

html, body, [class*="css"], .stApp { font-family: 'Poppins', sans-serif; }
.stApp {
  background-color: #eaf4ff;
  background-image:
    linear-gradient(rgba(120,160,210,.15) 1px, transparent 1px),
    linear-gradient(90deg, rgba(120,160,210,.15) 1px, transparent 1px);
  background-size: 28px 28px;
}
.block-container { padding-top: 1.5rem; max-width: 1150px; }
#MainMenu, footer, header {visibility: hidden;}

/* hero */
.hero {
  background: linear-gradient(135deg, #bfe0ff 0%, #ffd6e7 100%);
  border-radius: 28px; padding: 2rem 2.2rem; margin-bottom: 1.2rem;
  border: 3px solid #fff; box-shadow: 0 8px 0 rgba(255,111,165,.35);
  position: relative;
}
.hero h1 {
  font-family: 'Fredoka', sans-serif; font-weight: 700; font-size: 2.8rem; margin: 0;
  color: #ff6fa5; -webkit-text-stroke: 1.5px #fff; text-shadow: 3px 3px 0 #fff;
  letter-spacing: 1px;
}
.hero p { margin: .4rem 0 0 0; color: #3b3a55; font-size: 1.05rem; }
.sticker {
  position: absolute; top: 18px; right: 22px; background: #ffd48a;
  border: 2px solid #2d2a32; border-radius: 6px; padding: 6px 14px;
  font-family: 'Fredoka', sans-serif; font-weight: 600; font-size: .85rem;
  box-shadow: 3px 3px 0 #2d2a32; transform: rotate(2deg);
}

/* tabs */
.stTabs [data-baseweb="tab-list"] { gap: 10px; }
.stTabs [data-baseweb="tab"] {
  background: #fff; border-radius: 999px; padding: 8px 22px;
  font-family: 'Fredoka', sans-serif; font-weight: 600; border: 2px solid #cfe3f7;
}
.stTabs [aria-selected="true"] { background: #ff6fa5 !important; color: #fff !important; border-color: #ff6fa5; }
.stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"] { display: none; }

/* cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
  background: #fff; border-radius: 22px; border: 2px solid #d6e8fa !important;
  box-shadow: 0 5px 0 #d6e8fa;
}
.card-title { font-family: 'Fredoka', sans-serif; font-weight: 600; font-size: 1.25rem; margin-bottom: .3rem; }
.pink {color:#ff6fa5;} .blue {color:#3d8bd9;} .green {color:#37b36b;}

/* button */
div.stButton > button {
  width: 100%; background: #ff6fa5; color: #fff; border: 3px solid #2d2a32;
  border-radius: 16px; padding: .7rem 1rem; font-family: 'Fredoka', sans-serif;
  font-size: 1.2rem; font-weight: 600; box-shadow: 4px 4px 0 #2d2a32; transition: all .1s;
}
div.stButton > button:hover { background: #ff4f93; color:#fff; transform: translate(2px,2px); box-shadow: 2px 2px 0 #2d2a32; }

/* result */
.result { border-radius: 24px; padding: 1.5rem; text-align: center; border: 3px solid #2d2a32; box-shadow: 5px 5px 0 #2d2a32; }
.result.pass { background: #c9f5d9; } .result.fail { background: #ffd9d9; }
.result .big { font-family: 'Fredoka', sans-serif; font-size: 2rem; font-weight: 700; }
.bar { height: 22px; background: #fff; border: 2px solid #2d2a32; border-radius: 999px; overflow: hidden; margin: .8rem 0 .3rem; }
.bar > div { height: 100%; }
.tip { background: #fff7d6; border-left: 6px solid #ffb703; padding: .6rem .9rem; border-radius: 10px; margin: .4rem 0; }
.metric { background:#fff; border:2px solid #d6e8fa; border-radius:18px; padding:.8rem; text-align:center; }
.metric b { font-family:'Fredoka',sans-serif; font-size:1.8rem; color:#3d8bd9; }

/* tabs (newer Streamlit) */
button[role="tab"] { background:#fff; border-radius:999px; padding:8px 24px; border:2px solid #cfe3f7; margin-right:10px; height:auto; }
button[role="tab"] p { font-family:'Fredoka',sans-serif; font-weight:600; font-size:1.1rem; color:inherit; }
button[role="tab"][aria-selected="true"] { background:#ff6fa5; border-color:#ff6fa5; color:#fff; }
div[role="tablist"] { gap:4px; border-bottom:none; }
/* cards (newer Streamlit) */
div[class*="st-key-card_"] { background:#fff; border-radius:22px; border:2px solid #d6e8fa; box-shadow:0 5px 0 #d6e8fa; padding:.8rem 1rem; }
/* full-width button */
[data-testid="stButton"], [data-testid="stButton"] button { width:100% !important; }
[data-testid="stButton"] button p { font-size:1.25rem; font-family:'Fredoka',sans-serif; font-weight:600; }
/* ---- pill tabs, spaced out ---- */
div[role="tablist"] { gap: 18px !important; padding: 6px 4px 14px 4px; }
button[role="tab"] {
  border-radius: 999px !important; padding: 10px 30px !important; margin: 0 !important;
  background: #ffffff !important; border: 2px solid #bcd8f5 !important;
  box-shadow: 0 4px 0 #bcd8f5; height: auto !important; min-height: 0 !important;
  transition: all .15s;
}
button[role="tab"]:hover { background: #ffe3ee !important; border-color: #ff6fa5 !important; }
button[role="tab"][aria-selected="true"] {
  background: #ff6fa5 !important; border-color: #2d2a32 !important;
  box-shadow: 3px 3px 0 #2d2a32; transform: translateY(-2px);
}
button[role="tab"][aria-selected="true"] p { color: #ffffff !important; }
button[role="tab"] p { font-size: 1.15rem !important; }
[data-baseweb="tab-highlight"], [data-baseweb="tab-border"] { display: none !important; }
/* ---- round menu pills ---- */
div[class*="st-key-nav"] { margin-bottom: .8rem; }
div[class*="st-key-nav"] [role="group"], div[class*="st-key-nav"] div[data-testid="stButtonGroup"] { gap: 16px !important; flex-wrap: wrap; }
div[class*="st-key-nav"] button {
  border-radius: 999px !important; padding: 12px 34px !important; background: #ffffff !important;
  border: 2px solid #bcd8f5 !important; box-shadow: 0 4px 0 #bcd8f5; min-height: 0 !important;
}
div[class*="st-key-nav"] button p, div[class*="st-key-nav"] button div { font-family:'Fredoka',sans-serif !important; font-weight:600 !important; font-size:1.2rem !important; }
div[class*="st-key-nav"] button:hover { background:#ffe3ee !important; border-color:#ff6fa5 !important; }
div[class*="st-key-nav"] button[data-testid="stBaseButton-pillsActive"],
div[class*="st-key-nav"] button[aria-checked="true"],
div[class*="st-key-nav"] button[aria-pressed="true"] {
  background:#ff6fa5 !important; border-color:#2d2a32 !important; box-shadow:3px 3px 0 #2d2a32; color:#fff !important;
}
div[class*="st-key-nav"] button[data-testid="stBaseButton-pillsActive"] p,
div[class*="st-key-nav"] button[aria-checked="true"] p { color:#fff !important; }
div[class*="st-key-nav"] label { border-radius:999px; }
/* ---- animations ---- */
@keyframes fadeDown { from {opacity:0; transform:translateY(-24px);} to {opacity:1; transform:none;} }
@keyframes fadeUp   { from {opacity:0; transform:translateY(24px);}  to {opacity:1; transform:none;} }
@keyframes popIn    { 0% {opacity:0; transform:scale(.7);} 60% {transform:scale(1.06);} 100% {opacity:1; transform:scale(1);} }
@keyframes grow     { from {transform:scaleX(0);} to {transform:scaleX(1);} }
@keyframes floaty   { 0%,100% {transform:rotate(2deg) translateY(0);} 50% {transform:rotate(-2deg) translateY(-7px);} }
@keyframes pulse    { 0%,100% {box-shadow:4px 4px 0 #2d2a32, 0 0 0 0 rgba(255,111,165,.55);} 50% {box-shadow:4px 4px 0 #2d2a32, 0 0 0 14px rgba(255,111,165,0);} }
@keyframes shake    { 0%,100% {transform:translateX(0);} 20% {transform:translateX(-9px);} 40% {transform:translateX(9px);} 60% {transform:translateX(-6px);} 80% {transform:translateX(6px);} }
@keyframes slideIn  { from {opacity:0; transform:translateX(-24px);} to {opacity:1; transform:none;} }

.hero { animation: fadeDown .7s ease-out both; }
.sticker { animation: floaty 3s ease-in-out infinite; }
div[class*="st-key-card_"] { animation: fadeUp .6s ease-out both; transition: transform .2s; }
div[class*="st-key-card_"]:hover { transform: translateY(-4px); }
.result { animation: popIn .6s cubic-bezier(.2,.9,.3,1.2) both; }
.result.fail { animation: popIn .6s both, shake .6s .6s; }
.bar > div { transform-origin: left; animation: grow 1.2s .3s ease-out both; }
.tip { animation: slideIn .5s ease-out both; }
.tip:nth-of-type(2) { animation-delay: .15s; } .tip:nth-of-type(3) { animation-delay: .3s; }
[data-testid="stButton"] button { animation: pulse 2s infinite; }
[data-testid="stButton"] button:hover { transform: translate(2px,2px) scale(1.02); }
@media (prefers-reduced-motion: reduce) { * { animation: none !important; transition: none !important; } }
.gain { background:#37b36b; color:#fff; border-radius:999px; padding:2px 12px; font-weight:600; margin-left:8px; font-family:'Fredoka',sans-serif; }
.tip.boost { background:#d3f9d8; border-left-color:#37b36b; }
.tip.note { background:#e7f1ff; border-left-color:#3d8bd9; }
/* ---- keep text dark even if the viewer uses dark mode ---- */
.stApp { color: #2d2a32; }
[data-testid="stWidgetLabel"] p, [data-testid="stMarkdownContainer"] p, [data-testid="stCaptionContainer"] p,
.stRadio label p, .stCheckbox label p { color: #2d2a32; }
[data-testid="stButton"] button p { color: #ffffff !important; }
.hero p { color: #3b3a55; }
/* ---- about / footer ---- */
.about { background:#fff; border:2px solid #d6e8fa; border-radius:22px; box-shadow:0 5px 0 #d6e8fa; padding:1.2rem 1.5rem; margin-top:2rem; animation: fadeUp .6s ease-out both; }
.about-title { font-family:'Fredoka',sans-serif; font-weight:600; font-size:1.3rem; color:#ff6fa5; margin-bottom:.3rem; }
.about p { margin:.2rem 0 .6rem 0; color:#2d2a32; }
a.pill-link { display:inline-block; background:#fff; border:2px solid #2d2a32; border-radius:999px; padding:8px 20px; margin:6px 10px 0 0;
  font-family:'Fredoka',sans-serif; font-weight:600; color:#2d2a32 !important; text-decoration:none !important; box-shadow:3px 3px 0 #2d2a32; transition:all .15s; }
a.pill-link:hover { background:#ffd6e7; transform:translate(2px,2px); box-shadow:1px 1px 0 #2d2a32; }
[data-testid="stDownloadButton"] button { background:#ffd48a; border:2px solid #2d2a32; border-radius:999px; padding:8px 22px;
  box-shadow:3px 3px 0 #2d2a32; margin-top:10px; }
[data-testid="stDownloadButton"] button p { color:#2d2a32 !important; font-family:'Fredoka',sans-serif; font-weight:600; font-size:1.05rem; }
[data-testid="stDownloadButton"] button:hover { background:#ffc85c; border-color:#2d2a32; }
</style>
""", unsafe_allow_html=True)









@st.cache_resource
def load_model():
    return joblib.load("model/model.pkl")


model = load_model()

# ---------- HERO ----------
st.markdown("""
<div class="hero">
  <div class="sticker">AI &amp; DATA SCIENCE</div>
  <h1>Student Performance Predictor</h1>
  <p>An early-warning tool that predicts if a student will pass their final exam, powered by a Random Forest model.</p>
</div>
""", unsafe_allow_html=True)

PAGES = ["🔮 Predict", "📊 Insights", "🤖 Model"]
if hasattr(st, "pills"):
    page = st.pills("Menu", PAGES, default=PAGES[0], label_visibility="collapsed", key="nav")
else:
    page = st.radio("Menu", PAGES, horizontal=True, label_visibility="collapsed", key="nav")
if page is None:
    page = PAGES[0]

# ---------- TAB 1: PREDICT ----------
if page == PAGES[0]:
    left, right = st.columns([1.15, 1], gap="large")

    with left:
        with st.container(border=True, key="card_1"):
            st.markdown('<div class="card-title pink">📚 Study & Attendance</div>', unsafe_allow_html=True)
            c1, c2 = st.columns(2)
            hours = c1.slider("Weekly study time (hours)", 0, 23, 4)
            # the model was trained on 4 study-time groups, so convert hours to a group
            studytime = 1 if hours < 2 else 2 if hours <= 5 else 3 if hours <= 10 else 4
            failures = c2.slider("Past class failures", 0, 3, 0)
            absences = c1.slider("Absences", 0, 60, 4)
            higher = c2.radio("Wants higher education", ["yes", "no"], horizontal=True)

        with st.container(border=True, key="card_2"):
            st.markdown('<div class="card-title blue">🧑‍🎓 About the student</div>', unsafe_allow_html=True)
            c1, c2 = st.columns(2)
            sex = c1.selectbox("Sex", ["F", "M", "Other"])
            age = c2.slider("Age", 2, 50, 17)
            goout = c1.slider("Going out with friends (1-5)", 1, 5, 3)
            health = c2.slider("Health (1-5)", 1, 5, 3)

        with st.container(border=True, key="card_3"):
            st.markdown('<div class="card-title green">🏠 Home & Support</div>', unsafe_allow_html=True)
            c1, c2 = st.columns(2)
            medu = c1.slider("Mother's education (0-4)", 0, 4, 2)
            fedu = c2.slider("Father's education (0-4)", 0, 4, 2)
            schoolsup = c1.radio("Extra school support", ["yes", "no"], index=1, horizontal=True)
            famsup = c2.radio("Family support", ["yes", "no"], horizontal=True)
            internet = c1.radio("Internet at home", ["yes", "no"], horizontal=True)

    with right:
        predict = st.button("✨ Predict result")
        if predict:
            row = pd.DataFrame([{
                "age": age, "studytime": studytime, "failures": failures, "absences": absences,
                "goout": goout, "health": health, "Medu": medu, "Fedu": fedu,
                "sex": sex, "schoolsup": schoolsup, "famsup": famsup,
                "internet": internet, "higher": higher}])
            prob = float(model.predict_proba(row)[0][1])
            passed = prob >= 0.5
            color = "#37b36b" if passed else "#ff5c5c"
            title = "🎉 Likely to PASS" if passed else "⚠️ At risk of failing"
            st.markdown(f"""
            <div class="result {'pass' if passed else 'fail'}">
              <div class="big">{title}</div>
              <div class="bar"><div style="width:{prob*100:.0f}%; background:{color};"></div></div>
              <b>{prob:.0%}</b> chance of passing
            </div>""", unsafe_allow_html=True)

            if passed:
                components.html("""
                <script>
                // NONCE
                (function () {
                  var P; try { P = window.parent; P.document; } catch (e) { P = window; }
                  var colors = ["#ff6fa5", "#3d8bd9", "#ffd48a", "#37b36b", "#ffffff"];
                  function fire(c) {
                    c({particleCount: 140, spread: 100, origin: {y: 0.6}, colors: colors});
                    var end = Date.now() + 1600;
                    (function frame() {
                      c({particleCount: 6, angle: 60, spread: 60, origin: {x: 0}, colors: colors});
                      c({particleCount: 6, angle: 120, spread: 60, origin: {x: 1}, colors: colors});
                      if (Date.now() < end) requestAnimationFrame(frame);
                    })();
                  }
                  if (P.confetti) { fire(P.confetti); return; }
                  var sc = P.document.createElement("script");
                  sc.src = "https://cdn.jsdelivr.net/npm/canvas-confetti@1.9.3/dist/confetti.browser.min.js";
                  sc.onload = function () { fire(P.confetti); };
                  P.document.head.appendChild(sc);
                })();
                </script>
                """.replace("NONCE", str(random.random())), height=0)

            tips = []
            if sex == "Other":
                tips.append("The dataset only has F and M, so for Other the model ignores this field and uses the rest of the details.")
            if age < 15 or age > 22:
                tips.append("Heads up: the model learned from students aged 15 to 22, so this prediction is less reliable for this age.")
            # ---- what-if analysis: which changes would help the most? ----
            def what_if(changes):
                r = row.copy()
                for k, v in changes.items():
                    r[k] = v
                return float(model.predict_proba(r)[0][1])

            goal = {1: "at least 2 hours a week", 2: "more than 5 hours a week", 3: "more than 10 hours a week"}
            scenarios = []
            if studytime < 4:
                scenarios.append(("📚", f"Study {goal[studytime]}", {"studytime": studytime + 1}))
            if absences > 0:
                scenarios.append(("🏫", f"Cut absences from {absences} to {absences // 2}", {"absences": absences // 2}))
            if goout >= 4:
                scenarios.append(("🎈", "Go out a little less (down to 2 on the scale)", {"goout": 2}))
            if schoolsup == "no":
                scenarios.append(("🧑‍🏫", "Join extra school support or tuition", {"schoolsup": "yes"}))
            if famsup == "no":
                scenarios.append(("👨‍👩‍👧", "Ask your family for study support", {"famsup": "yes"}))
            if internet == "no":
                scenarios.append(("🌐", "Get internet access for study", {"internet": "yes"}))
            if higher == "no":
                scenarios.append(("🎯", "Set a goal for higher education", {"higher": "yes"}))

            ranked = []
            for icon, text, ch in scenarios:
                gain = what_if(ch) - prob
                if gain > 0.01:
                    ranked.append((gain, icon, text, ch))
            ranked.sort(key=lambda x: x[0], reverse=True)
            top = ranked[:4]

            st.markdown("#### 🚀 How to improve your score")
            if top:
                for gain, icon, text, _ in top:
                    st.markdown(f'<div class="tip">{icon} <b>{text}</b> <span class="gain">+{gain*100:.0f}%</span></div>',
                                unsafe_allow_html=True)
                combined = {}
                for _, _, _, ch in top:
                    combined.update(ch)
                best = what_if(combined)
                st.markdown(f'<div class="tip boost">✨ Doing these together could raise your chance of passing '
                            f'from <b>{prob:.0%}</b> to about <b>{best:.0%}</b>.</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="tip">Great habits! Keep it up. 🌟</div>', unsafe_allow_html=True)

            st.markdown("#### 🌱 Study habits that help")
            habits = ["Make a weekly timetable and stick to it.",
                      "Study in 25-minute blocks with short breaks.",
                      "Ask teachers about topics you find hard, early."]
            if failures > 0:
                habits.insert(0, "Past failures can't be changed, but extra revision on weak subjects really helps.")
            for h in habits[:4]:
                st.markdown(f'<div class="tip">{h}</div>', unsafe_allow_html=True)

            for t in tips:
                st.markdown(f'<div class="tip note">ℹ️ {t}</div>', unsafe_allow_html=True)
            st.caption("Gains are estimates from the model. They show patterns in the data, not guaranteed results.")
        else:
            st.markdown("""
            <div class="result" style="background:#fff;">
              <div class="big">👈 Fill in the details</div>
              <p>Then press <b>Predict result</b> to see the magic.</p>
            </div>""", unsafe_allow_html=True)

# ---------- TAB 2: INSIGHTS ----------
if page == PAGES[1]:
    st.markdown("### What the data says")
    charts = [
        ("images/01_pass_fail.png", "Pass vs fail balance"),
        ("images/02_studytime.png", "Pass rate by study time"),
        ("images/03_failures.png", "Pass rate by past failures"),
        ("images/04_absences.png", "Absences distribution"),
        ("images/05_correlation.png", "Correlation heatmap"),
    ]
    cols = st.columns(2, gap="large")
    for i, (path, cap) in enumerate(charts):
        if os.path.exists(path):
            with cols[i % 2]:
                with st.container(border=True, key=f"card_chart_{i}"):
                    st.image(path, caption=cap, use_container_width=True)

# ---------- TAB 3: MODEL ----------
if page == PAGES[2]:
    m = json.load(open("model/metrics.json"))
    best = m["results"][m["best"]]
    st.markdown(f"### Best model: **{m['best']}**")
    c = st.columns(4)
    for col, (label, key) in zip(c, [("Accuracy", "accuracy"), ("Precision", "precision"),
                                     ("Recall", "recall"), ("F1 score", "f1")]):
        col.markdown(f'<div class="metric">{label}<br><b>{best[key]:.0%}</b></div>', unsafe_allow_html=True)
    st.markdown("#### All models compared")
    st.dataframe(pd.DataFrame(m["results"]).T, use_container_width=True)
    if os.path.exists("images/06_confusion_matrix.png"):
        with st.container(border=True, key="card_5"):
            st.image("images/06_confusion_matrix.png", width=420)
    st.caption("Built by Priya Asmaniwala · Python · scikit-learn · Streamlit")


# ---------- ABOUT THE CREATOR (shown on every page) ----------
links = [("🐙 GitHub", GITHUB_URL), ("💻 Source code", REPO_URL)]
if LINKEDIN_URL:
    links.append(("💼 LinkedIn", LINKEDIN_URL))
if EMAIL:
    links.append(("✉️ Email", f"mailto:{EMAIL}"))
pills = "".join(f'<a class="pill-link" href="{u}" target="_blank">{t}</a>' for t, u in links)
st.markdown(
    '<div class="about"><div class="about-title">👩‍💻 About the creator</div>'
    '<p><b>Priya Asmaniwala</b> · Creative Designer &amp; AI Student<br>'
    'B.Sc. Artificial Intelligence &amp; Data Science · Surat, Gujarat, India</p>'
    f'<div>{pills}</div></div>', unsafe_allow_html=True)
if os.path.exists(RESUME_FILE):
    with open(RESUME_FILE, "rb") as f:
        st.download_button("📄 Download my resume", f, file_name="Priya_Asmaniwala_Resume.pdf",
                           mime="application/pdf")
