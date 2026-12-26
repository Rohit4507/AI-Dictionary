"""
AI ShabdKosh — एआई शब्दकोश
English → Hindi dictionary of AI / Machine Learning / Data Science technical terms.

Deploy:  streamlit run app.py
Cloud:   push this folder to GitHub → share.streamlit.io → New app
"""

import io
import re
import csv
import json
import base64
import random
import difflib
import unicodedata
from pathlib import Path

import streamlit as st
import pandas as pd

# ----------------------------------------------------------------------------
# Page setup
# ----------------------------------------------------------------------------
st.set_page_config(
    page_title="AI ShabdKosh — AI Dictionary (English → हिंदी)",
    page_icon="📘",
    layout="wide",
    initial_sidebar_state="expanded",
)

BASE = Path(__file__).parent
DATA_FILE = BASE / "data" / "ai_dictionary.json"

# ----------------------------------------------------------------------------
# Strings (UI language toggle: English / हिंदी)
# ----------------------------------------------------------------------------
STR = {
    "en": {
        "tagline": "AI · Machine Learning · Data Science — technical words explained in simple Hindi",
        "search": "🔍 Search a term (English / हिंदी / roman)",
        "search_ph": "e.g. overfitting, टोकन, embedding",
        "category": "Category",
        "all": "All",
        "letter": "Starts with",
        "fav_only": "⭐ Show favourites only",
        "ui_lang": "Interface language",
        "mode": "Open",
        "modes": ["📖 Dictionary", "🔤 A–Z Index", "🎴 Flashcards", "🧠 Quiz", "📊 Stats", "ℹ️ About"],
        "dict": "Dictionary", "az": "A–Z Index", "flash": "Flashcards", "quiz": "Quiz",
        "stats": "Stats", "about": "About",
        "results": "results",
        "no_results": "Koi result nahi mila.",
        "did_you_mean": "Kya aap ye poochna chahte the?",
        "wod": "🌅 Word of the day",
        "pron": "Kaise bolein",
        "simple": "Simple explanation",
        "example": "Example",
        "related": "Related terms",
        "fav": "⭐", "favourites": "Favourites", "fav_add": "⭐ Save", "fav_remove": "⭐ Saved",
        "download": "⬇️ Download",
        "copy": "📋 Copy",
        "copied": "Copy ke liye neeche text select karein:",
        "back": "← Back", "next": "Next →", "flip": "🔄 Flip card", "shuffle": "🔀 Shuffle",
        "q": "Question", "of": "of", "submit": "Submit answer", "restart": "🔁 Restart quiz",
        "your_score": "Aapka score", "correct": "Sahi!", "wrong": "Galat",
        "take_quiz": "Is dictionary se quiz shuru karein.",
        "flash_hint": "Card par click karke ulatें (flip) — English ↔ हिंदी.",
        "az_hint": "Letter chunein, phir card par click karke detail dekhein.",
        "terms": "terms",
        "cats": "categories",
        "per_cat": "Terms per category",
        "letters": "Terms by first letter",
        "top_cats": "Top categories",
        "about_body": "This is a free, open dictionary...",
        "sources": "Sources & references",
        "deploy": "Deploy on Streamlit Cloud",
        "contribute": "Contribute",
        "clear": "✖ Clear filters",
        "audio": "🔊",
        "no_audio": "Audio abhi available nahi (gTTS install karein).",
        "filter_hint": "Search English term, Hindi meaning, roman spelling, category ya example — sab mein chalta hai.",
        "showing": "Showing",
        "total": "Total",
        "random": "🎲 Random word",
        "abbr": "abbr",
        "speak_en": "🔊 English",
        "speak_hi": "🔊 हिंदी",
    },
    "hi": {
        "tagline": "AI · मशीन लर्निंग · डेटा विज्ञान — तकनीकी शब्द सरल हिंदी में",
        "search": "🔍 शब्द खोजें (English / हिंदी / roman)",
        "search_ph": "जैसे: overfitting, टोकन, embedding",
        "category": "श्रेणी",
        "all": "सभी",
        "letter": "शुरुआत",
        "fav_only": "⭐ सिर्फ पसंदीदा",
        "ui_lang": "इंटरफ़ेस की भाषा",
        "mode": "खोलें",
        "modes": ["📖 शब्दकोश", "🔤 अ–ही सूची", "🎴 फ़्लैशकार्ड", "🧠 परीक्षा", "📊 आंकड़े", "ℹ️ परिचय"],
        "dict": "शब्दकोश", "az": "अ–ही सूची", "flash": "फ़्लैशकार्ड", "quiz": "परीक्षा",
        "stats": "आंकड़े", "about": "परिचय",
        "results": "परिणाम",
        "no_results": "कोई परिणाम नहीं मिला।",
        "did_you_mean": "क्या आप यह पूछना चाहते थे?",
        "wod": "🌅 आज का शब्द",
        "pron": "कैसे बोलें",
        "simple": "सरल व्याख्या",
        "example": "उदाहरण",
        "related": "संबंधित शब्द",
        "fav": "⭐", "favourites": "पसंदीदा", "fav_add": "⭐ सहेजें", "fav_remove": "⭐ सहेजा गया",
        "download": "⬇️ डाउनलोड",
        "copy": "📋 कॉपी",
        "copied": "कॉपी करने के लिए नीचे टेक्स्ट चुनें:",
        "back": "← पीछे", "next": "आगे →", "flip": "🔄 कार्ड उलटें", "shuffle": "🔀 फेंटें",
        "q": "प्रश्न", "of": "में से", "submit": "उत्तर जमा करें", "restart": "🔁 परीक्षा फिर से",
        "your_score": "आपका स्कोर", "correct": "सही!", "wrong": "गलत",
        "take_quiz": "इस शब्दकोश से परीक्षा शुरू करें।",
        "flash_hint": "कार्ड पर क्लिक करके उलटें — English ↔ हिंदी।",
        "az_hint": "अक्षर चुनें, फिर कार्ड पर क्लिक करके विवरण देखें।",
        "terms": "शब्द",
        "cats": "श्रेणियाँ",
        "per_cat": "श्रेणी के अनुसार शब्द",
        "letters": "पहले अक्षर के अनुसार",
        "top_cats": "प्रमुख श्रेणियाँ",
        "about_body": "यह एक मुफ़्त, खुला शब्दकोश है...",
        "sources": "स्रोत और संदर्भ",
        "deploy": "Streamlit Cloud पर ज़ारी करें",
        "contribute": "योगदान",
        "clear": "✖ फ़िल्टर हटाएँ",
        "audio": "🔊",
        "no_audio": "ऑडियो अभी उपलब्ध नहीं है (gTTS इंस्टॉल करें)।",
        "filter_hint": "English शब्द, हिंदी अर्थ, roman spelling, श्रेणी या उदाहरण — सब में खोजता है।",
        "showing": "दिखा रहे हैं",
        "total": "कुल",
        "random": "🎲 कोई भी शब्द",
        "abbr": "संक्षिप्त",
        "speak_en": "🔊 English",
        "speak_hi": "🔊 हिंदी",
    },
}


# ----------------------------------------------------------------------------
# Data loading
# ----------------------------------------------------------------------------
@st.cache_data(show_spinner=False)
def load_data(path=str(DATA_FILE), mtime: float = 0.0):
    # mtime is part of the cache key so edits to the JSON show up without a restart
    with open(path, encoding="utf-8") as f:
        raw = json.load(f)
    cats = raw["categories"]
    terms = raw["terms"]
    for t in terms:
        t["category_label"] = cats.get(t["category"], t["category"])
    terms.sort(key=lambda x: x["term"].lower())
    return raw["meta"], cats, terms


META, CATS, TERMS = load_data(str(DATA_FILE), DATA_FILE.stat().st_mtime)
ALL_LETTERS = sorted({t["term"][0].upper() for t in TERMS if t["term"] and t["term"][0].isalpha()})
CAT_OPTIONS = [CATS[k] for k in CATS]


# ----------------------------------------------------------------------------
# Helpers
# ----------------------------------------------------------------------------
def normalize(s: str) -> str:
    s = unicodedata.normalize("NFKC", str(s)).lower()
    return re.sub(r"\s+", " ", s).strip()


def resolve_related(name, terms_by_name, abbr_map):
    """Resolve a related label to a real term (exact, then abbreviation, then alias)."""
    if name in terms_by_name:
        return name
    if name in abbr_map:
        return abbr_map[name]
    aliases = {
        "Speech Recognition": "Automatic Speech Recognition",
        "Drift": "Data Drift",
        "LLM": "Large Language Model",
        "RAG": "Retrieval-Augmented Generation",
        "NLP": "Natural Language Processing",
        "CNN": "Convolutional Neural Network",
        "LSTM": "Long Short-Term Memory",
        "RPA": "Robotic Process Automation",
        "GRU": "Gated Recurrent Unit",
        "LoRA": "Low-Rank Adaptation",
        "GAN": "Generative Adversarial Network",
        "RMSE": "Root Mean Squared Error",
        "Bias": "Statistical Bias",
        "Graph Neural Network": "Graph",
    }
    return aliases.get(name, name)


@st.cache_data(show_spinner=False)
def build_maps(_terms):
    by_name = {t["term"]: t for t in _terms}
    abbr = {}
    for t in _terms:
        if t.get("abbr"):
            abbr[t["abbr"]] = t["term"]
    return by_name, abbr


BY_NAME, ABBR_MAP = build_maps(TERMS)


def score_term(t, q):
    q = normalize(q)
    if not q:
        return 1
    fields = {
        "term": t["term"], "abbr": t.get("abbr", ""), "hindi": t["hindi"],
        "roman": t["roman"], "cat": t["category_label"],
        "simple": t["simple"], "example": t["example"],
    }
    best = 0.0
    for key, val in fields.items():
        v = normalize(val)
        if not v:
            continue
        if key == "term" and v == q:
            return 100.0
        if key == "term" and v.startswith(q):
            return 90.0
        if key == "abbr" and v == q:
            return 85.0
        if key == "hindi" and q in v:
            return 80.0
        if q in v:
            best = max(best, 50.0)
        if v.startswith(q):
            best = max(best, 45.0)
        ratio = difflib.SequenceMatcher(None, q, v).ratio()
        if ratio > 0.8:
            best = max(best, 30.0 + ratio * 10)
    return best


def filtered_terms(q, cats_sel, letter, fav_only, favs):
    out = TERMS
    if cats_sel:
        out = [t for t in out if t["category_label"] in cats_sel]
    if letter and letter != "All":
        out = [t for t in out if t["term"].upper().startswith(letter)]
    if fav_only:
        out = [t for t in out if t["term"] in favs]
    if q:
        scored = [(score_term(t, q), t) for t in out]
        scored = [(s, t) for s, t in scored if s > 0]
        scored.sort(key=lambda x: -x[0])
        out = [t for _, t in scored]
    return out


def suggestions(q, limit=6):
    qn = normalize(q)
    pool = [t["term"] for t in TERMS]
    close = difflib.get_close_matches(qn, [normalize(p) for p in pool], n=limit, cutoff=0.55)
    norm_to_orig = {normalize(p): p for p in pool}
    return [norm_to_orig[c] for c in close]


def to_csv(terms):
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["term", "abbr", "hindi", "roman", "category", "simple", "example", "related"])
    for t in terms:
        w.writerow([t["term"], t.get("abbr", ""), t["hindi"], t["roman"],
                    t["category_label"], t["simple"], t["example"], "; ".join(t["related"])])
    return buf.getvalue().encode("utf-8-sig")


def to_json(terms):
    return json.dumps([{k: t.get(k, "") for k in
                        ["term", "abbr", "hindi", "roman", "category", "simple", "example", "related"]}
                       for t in terms], ensure_ascii=False, indent=2).encode("utf-8")


# ----------------------------------------------------------------------------
# Optional text-to-speech (gTTS)
# ----------------------------------------------------------------------------
TTS_OK = False
try:
    from gtts import gTTS  # noqa
    TTS_OK = True
except Exception:
    TTS_OK = False


@st.cache_data(show_spinner=False)
def make_audio(text, lang):
    from gtts import gTTS
    fp = io.BytesIO()
    gTTS(text=text, lang=lang, slow=False).write_to_fp(fp)
    return base64.b64encode(fp.getvalue()).decode("ascii")


# ----------------------------------------------------------------------------
# Styling
# ----------------------------------------------------------------------------
st.markdown(
    """
    <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Devanagari:wght@400;600;700&family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
    <style>
      html, body, [class*="css"] { font-family: 'Inter','Noto Sans Devanagari','Nirmala UI','Mangal',sans-serif; }
      .hi { font-family: 'Noto Sans Devanagari','Nirmala UI','Mangal',sans-serif; }
      .term-card { border: 1px solid rgba(150,150,150,.25); border-radius: 14px; padding: 16px 18px;
                   margin-bottom: 14px; background: rgba(255,255,255,.02); }
      .term-name { font-size: 20px; font-weight: 700; }
      .term-hindi { font-size: 26px; font-weight: 700; color: #e8590c; margin: 2px 0 4px; }
      .roman { color: #868e96; font-style: italic; font-size: 13px; }
      .badge { display:inline-block; font-size: 11px; padding: 2px 9px; border-radius: 999px;
               background: rgba(232,89,12,.14); color: #e8590c; margin-left: 8px; vertical-align: middle; }
      .cat-chip { display:inline-block; font-size: 11.5px; padding: 3px 10px; border-radius: 999px;
                  background: rgba(76,175,80,.15); color: #2b8a3e; margin: 3px 6px 0 0; }
      .related-chip { display:inline-block; font-size: 12px; padding: 3px 10px; border-radius: 999px;
                      background: rgba(30,136,229,.13); color: #1971c2; margin: 3px 6px 0 0; cursor:pointer; }
      .example { border-left: 3px solid #fab005; padding-left: 10px; color: #495057; font-size: 14px; }
      .hero { padding: 22px 24px; border-radius: 16px; margin-bottom: 18px;
              background: linear-gradient(135deg,#fff4e6 0%,#ffe8cc 55%,#d3f9d8 100%); }
      .hero h1 { margin:0; font-size: 30px; }
      .flashcard { border-radius: 18px; padding: 40px 26px; text-align:center; min-height: 260px;
                   display:flex; flex-direction:column; justify-content:center; }
      .flash-front { font-size: 40px; font-weight: 700; }
      .flash-back-hi { font-size: 44px; font-weight: 700; color:#e8590c; }
    </style>
    """,
    unsafe_allow_html=True,
)


# ----------------------------------------------------------------------------
# Session state
# ----------------------------------------------------------------------------
def init_state():
    defaults = {
        "ui_lang": "en", "q": "", "cats": [], "letter": "All", "fav_only": False,
        "favs": set(), "mode": 0, "copied": None, "audio_term": None, "limit": 60,
        "flash": {"idx": 0, "flip": False, "order": None},
        "quiz": None, "wod": None,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


init_state()
S = STR[st.session_state["ui_lang"]]


# ----------------------------------------------------------------------------
# Sidebar
# ----------------------------------------------------------------------------
with st.sidebar:
    st.title("📘 AI ShabdKosh")
    st.caption("English → हिंदी · AI / ML / Data Science")
    lang_sel = st.selectbox(S["ui_lang"], ["en", "hi"],
                            index=0 if st.session_state["ui_lang"] == "en" else 1,
                            key="ui_lang_sel", format_func=lambda x: "English" if x == "en" else "हिंदी",
                            help="UI language बदलें")
    if lang_sel != st.session_state["ui_lang"]:
        st.session_state["ui_lang"] = lang_sel
        st.rerun()
    st.markdown("---")

    st.text_input(S["search"], key="q", placeholder=S["search_ph"])

    # category multiselect
    st.multiselect(S["category"], CAT_OPTIONS, key="cats")
    st.selectbox(S["letter"], ["All"] + ALL_LETTERS, key="letter")
    st.checkbox(S["fav_only"], key="fav_only")
    st.caption(S["filter_hint"])
    st.markdown("---")

    st.radio(S["mode"], list(range(len(S["modes"]))), key="mode", horizontal=False,
             format_func=lambda i: S["modes"][i])
    st.markdown("---")

    cur = filtered_terms(st.session_state["q"], st.session_state["cats"],
                         st.session_state["letter"], st.session_state["fav_only"],
                         st.session_state["favs"])
    st.download_button(f'{S["download"]} CSV ({len(cur)})', to_csv(cur),
                       file_name="ai_shabdkosh.csv", mime="text/csv", use_container_width=True)
    st.download_button(f'{S["download"]} JSON ({len(cur)})', to_json(cur),
                       file_name="ai_shabdkosh.json", mime="application/json", use_container_width=True)
    if st.button(S["clear"], use_container_width=True):
        st.session_state.update(q="", cats=[], letter="All", fav_only=False)
        st.rerun()
    st.markdown("---")
    st.caption(f'{len(TERMS)} {S["terms"]} · {len(CATS)} {S["cats"]} · v{META.get("version","1.0")}')


# ----------------------------------------------------------------------------
# Header / hero
# ----------------------------------------------------------------------------
with st.container():
    st.markdown(
        f'''<div class="hero">
              <h1>📘 AI ShabdKosh <span style="font-size:22px">एआई शब्दकोश</span></h1>
              <div class="hi" style="font-size:17px;margin-top:4px">{S["tagline"]}</div>
              <div style="margin-top:10px;font-size:13px">
                <b>{len(TERMS)}</b> {S["terms"]} · <b>{len(CATS)}</b> {S["cats"]} ·
                <span class="hi">{META["title_hindi"]}</span>
              </div>
            </div>''',
        unsafe_allow_html=True,
    )


# ----------------------------------------------------------------------------
# Term card
# ----------------------------------------------------------------------------
def term_card(t, idx=0):
    fav = t["term"] in st.session_state["favs"]
    with st.container():
        st.markdown('<div class="term-card">', unsafe_allow_html=True)
        c1, c2, c3 = st.columns([5, 2, 1])
        with c1:
            st.markdown(f'<div class="term-name">{t["term"]}'
                        + (f'<span class="badge">{t["abbr"]}</span>' if t.get("abbr") else '')
                        + '</div>', unsafe_allow_html=True)
        with c2:
            st.markdown(f'<div class="term-hindi hi">{t["hindi"]}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="roman">{S["pron"]}: {t["roman"]}</div>', unsafe_allow_html=True)
        with c3:
            if st.button("⭐" if not fav else "★", key=f"fav_{t['term']}", help=S["fav_add"]):
                favs = st.session_state["favs"]
                if fav:
                    favs.discard(t["term"])
                else:
                    favs.add(t["term"])
                st.session_state["favs"] = favs
                st.rerun()

        st.markdown(f'<div class="hi" style="font-size:15.5px;margin-top:6px">{t["simple"]}</div>',
                    unsafe_allow_html=True)
        st.markdown(f'<div class="example hi">{S["example"]}: {t["example"]}</div>',
                    unsafe_allow_html=True)
        st.markdown(f'<span class="cat-chip">{t["category_label"]}</span>', unsafe_allow_html=True)

        rel = [resolve_related(r, BY_NAME, ABBR_MAP) for r in t["related"]]
        rel = [r for r in rel if r in BY_NAME]
        if rel:
            st.markdown(f'<div style="margin-top:8px">{S["related"]}: ' +
                        "".join(f'<span class="related-chip">{r}</span>' for r in rel[:8]) +
                        '</div>', unsafe_allow_html=True)

        b1, b2, b3 = st.columns([1, 1, 4])
        with b1:
            if st.button(S["copy"], key=f"copy_{t['term']}"):
                st.session_state["copied"] = t["term"]
                st.rerun()
        with b2:
            if TTS_OK:
                if st.button("🔊", key=f"audio_{t['term']}", help=S["speak_en"] + " / " + S["speak_hi"]):
                    st.session_state["audio_term"] = t["term"]
                    st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    if st.session_state["copied"] == t["term"]:
        txt = f'{t["term"]} — {t["hindi"]} ({t["roman"]}) — {t["simple"]}'
        st.caption(S["copied"])
        st.code(txt, language=None)
        st.session_state["copied"] = None

    if TTS_OK and st.session_state["audio_term"] == t["term"]:
        try:
            src = make_audio(f'{t["term"]}. {t["hindi"]}', "hi")
            st.audio(f"data:audio/mp3;base64,{src}", format="audio/mp3")
        except Exception as e:
            st.caption(f"🔇 {e}")
        st.session_state["audio_term"] = None


def word_of_day():
    if st.session_state["wod"] is None:
        day = int(pd.Timestamp.today().timestamp()) // 86400
        st.session_state["wod"] = TERMS[day % len(TERMS)]["term"]
    return BY_NAME[st.session_state["wod"]]


# ----------------------------------------------------------------------------
# Modes
# ----------------------------------------------------------------------------
mode = st.session_state["mode"]

if mode == 0:  # Dictionary
    st.subheader(S["dict"])
    wod = word_of_day()
    st.markdown(f'<div class="hi" style="font-size:14px"><b>{S["wod"]}:</b> '
                f'{wod["term"]} — {wod["hindi"]} ({wod["roman"]})</div>',
                unsafe_allow_html=True)
    if st.button(S["random"]):
        st.session_state["wod"] = random.choice(TERMS)["term"]
        st.rerun()
    st.markdown("---")

    res = filtered_terms(st.session_state["q"], st.session_state["cats"],
                         st.session_state["letter"], st.session_state["fav_only"],
                         st.session_state["favs"])
    st.markdown(f'<div style="color:#868e96;font-size:13px">{S["showing"]} {len(res)} {S["results"]}</div>',
                unsafe_allow_html=True)

    if not res:
        st.info(S["no_results"])
        q = st.session_state["q"]
        if q:
            sug = suggestions(q)
            if sug:
                st.markdown(S["did_you_mean"])
                cols = st.columns(min(len(sug), 4))
                for col, s in zip(cols, sug):
                    with col:
                        if st.button(s, key=f"sugg_{s}"):
                            st.session_state["q"] = s
                            st.rerun()
    else:
        limit = st.session_state["limit"]
        for i, t in enumerate(res[:limit]):
            term_card(t, i)
        if len(res) > limit:
            st.markdown(f'<div style="text-align:center;color:#868e96;font-size:13px">'
                        f'{S["showing"]} {limit} / {len(res)}</div>', unsafe_allow_html=True)
            if st.button("➕ " + ("Show more" if st.session_state["ui_lang"] == "en" else "और दिखाएँ"),
                         key="show_more"):
                st.session_state["limit"] = limit + 60
                st.rerun()

elif mode == 1:  # A–Z
    st.subheader(S["az"])
    st.caption(S["az_hint"])
    letters = ["All"] + ALL_LETTERS
    per_row = 13
    for r in range(0, len(letters), per_row):
        row = letters[r:r + per_row]
        cols = st.columns(per_row)
        for col, L in zip(cols, row):
            with col:
                active = st.session_state["letter"] == L
                if st.button(L, key=f"az_{L}", type="primary" if active else "secondary"):
                    st.session_state["letter"] = L
                    st.rerun()
    st.markdown("---")
    res = filtered_terms("", st.session_state["cats"], st.session_state["letter"],
                         st.session_state["fav_only"], st.session_state["favs"])
    st.markdown(f'{S["showing"]} {len(res)} {S["results"]}')
    for i, t in enumerate(res):
        term_card(t, i)

elif mode == 2:  # Flashcards
    st.subheader(S["flash"])
    st.caption(S["flash_hint"])
    fl = st.session_state["flash"]
    pool = filtered_terms(st.session_state["q"], st.session_state["cats"], "All", False, set())
    if not pool:
        st.warning(S["no_results"])
    else:
        if fl["order"] is None or fl.get("pool_len") != len(pool):
            fl["order"] = list(range(len(pool)))
            random.shuffle(fl["order"])
            fl["idx"] = 0
            fl["pool_len"] = len(pool)
        idx = fl["idx"] % len(pool)
        t = pool[fl["order"][idx]]

        b1, b2, b3, b4, b5 = st.columns([1, 1, 1, 1, 2])
        with b1:
            if st.button(S["back"], key="fl_prev"):
                fl["idx"] = (fl["idx"] - 1) % len(pool); fl["flip"] = False; st.rerun()
        with b2:
            if st.button(S["flip"], key="fl_flip"):
                fl["flip"] = not fl["flip"]; st.rerun()
        with b3:
            if st.button(S["next"], key="fl_next"):
                fl["idx"] = (fl["idx"] + 1) % len(pool); fl["flip"] = False; st.rerun()
        with b4:
            if st.button(S["shuffle"], key="fl_shuf"):
                random.shuffle(fl["order"]); fl["idx"] = 0; fl["flip"] = False; st.rerun()
        with b5:
            st.markdown(f'<div style="text-align:right;color:#868e96">{idx+1} / {len(pool)}</div>',
                        unsafe_allow_html=True)

        if not fl["flip"]:
            st.markdown(f'<div class="flashcard" style="background:rgba(232,89,12,.07)">'
                        f'<div class="flash-front">{t["term"]}</div>'
                        f'<div class="roman" style="margin-top:10px">'
                        f'({t["roman"]})</div></div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="flashcard" style="background:rgba(76,175,80,.08)">'
                        f'<div class="flash-back-hi hi">{t["hindi"]}</div>'
                        f'<div class="hi" style="margin-top:14px;font-size:15px">{t["simple"]}</div>'
                        f'<div class="example hi" style="margin-top:10px;text-align:left">'
                        f'{t["example"]}</div>'
                        f'<div style="margin-top:8px"><span class="cat-chip">{t["category_label"]}</span></div>'
                        f'</div>', unsafe_allow_html=True)

elif mode == 3:  # Quiz
    st.subheader(S["quiz"])
    pool = filtered_terms(st.session_state["q"], st.session_state["cats"], "All", False, set())
    if len(pool) < 4:
        st.warning(S["no_results"])
    else:
        quiz = st.session_state["quiz"]
        if quiz is None or quiz.get("pool_len") != len(pool):
            qs = random.sample(pool, min(5, len(pool)))
            opts = []
            for q in qs:
                distract = random.sample([x for x in pool if x["term"] != q["term"]], 3)
                choices = [q["hindi"]] + [d["hindi"] for d in distract]
                random.shuffle(choices)
                opts.append(choices)
            st.session_state["quiz"] = {"qs": qs, "opts": opts, "i": 0, "score": 0,
                                        "done": False, "pool_len": len(pool)}
            quiz = st.session_state["quiz"]

        if not quiz["done"]:
            q = quiz["qs"][quiz["i"]]
            st.markdown(f'<div style="color:#868e96;font-size:13px">'
                        f'{S["q"]} {quiz["i"]+1} {S["of"]} {len(quiz["qs"])}</div>',
                        unsafe_allow_html=True)
            st.markdown(f'<div class="term-name" style="font-size:24px;margin:8px 0">'
                        f'{q["term"]}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="roman">{q["roman"]}</div>', unsafe_allow_html=True)
            choice = st.radio("इसका हिंदी अर्थ चुनें / Choose the Hindi meaning",
                              quiz["opts"][quiz["i"]], key=f"quiz_choice_{quiz['i']}")
            if st.button(S["submit"], key="quiz_submit"):
                if choice == q["hindi"]:
                    quiz["score"] += 1
                    st.toast(S["correct"])
                else:
                    st.toast(S["wrong"])
                quiz["i"] += 1
                if quiz["i"] >= len(quiz["qs"]):
                    quiz["done"] = True
                st.session_state["quiz"] = quiz
                st.rerun()
        else:
            sc = quiz["score"]
            total = len(quiz["qs"])
            st.markdown(f'<div style="text-align:center;padding:26px;border-radius:16px;'
                        f'background:rgba(76,175,80,.1)">'
                        f'<div style="font-size:20px">{S["your_score"]}</div>'
                        f'<div style="font-size:52px;font-weight:800;color:#2b8a3e">{sc}/{total}</div>'
                        f'<div class="hi" style="font-size:16px">'
                        + ("शाबाश! 🎉" if st.session_state["ui_lang"] == "hi" else "Well done! 🎉") +
                        f'</div></div>', unsafe_allow_html=True)
            if st.button(S["restart"], key="quiz_restart"):
                st.session_state["quiz"] = None
                st.rerun()

elif mode == 4:  # Stats
    st.subheader(S["stats"])
    m1, m2, m3 = st.columns(3)
    m1.metric(S["total"], f"{len(TERMS)}")
    m2.metric(S["cats"], f"{len(CATS)}")
    m3.metric("⭐ " + S["favourites"], f"{len(st.session_state['favs'])}")

    df = pd.DataFrame([{"category": t["category_label"], "letter": t["term"][0].upper()}
                       for t in TERMS])
    st.markdown("### " + S["per_cat"])
    st.bar_chart(df["category"].value_counts().sort_values(), horizontal=True)
    st.markdown("### " + S["letters"])
    letters = df[df["letter"].str.isalpha()]["letter"].value_counts().sort_index()
    st.bar_chart(letters)

    st.markdown("### " + S["top_cats"])
    for cat, cnt in df["category"].value_counts().head(5).items():
        st.markdown(f'- **{cat}** — {cnt} {S["terms"]}')

elif mode == 5:  # About
    st.subheader(S["about"])
    st.markdown(
        f"""
        **AI ShabdKosh (एआई शब्दकोश)** — {S["about_body"]}

        Har entry mein hai:
        - **English term** + abbreviation
        - **हिंदी अर्थ** (Devanagari) + roman pronunciation
        - **सरल व्याख्या** Hinglish में
        - **उदाहरण** वाक्य
        - **श्रेणी** और **संबंधित शब्द**

        ### {S["sources"]}
        """ + "\n".join(f"- {s}" for s in META.get("sources", [])) +
        f"""

        ### {S["deploy"]}
        1. Is folder ko ek **public GitHub repo** mein daalein (`app.py`, `data/`, `requirements.txt`).
        2. [share.streamlit.io](https://share.streamlit.io) par GitHub se sign in karein → **New app**.
        3. Repo, branch aur `app.py` chunein → **Deploy**.
        4. Har naya commit par app apne aap update ho jaati hai.

        Docker ke liye `Dockerfile` bhi repo mein hai.

        ### {S["contribute"]}
        `data/ai_dictionary.json` mein naya shabd add karein (same format) — pull request bhejein.
        """
    )

# footer
st.markdown("---")
st.caption("📘 AI ShabdKosh · free & open · built with Streamlit · " +
           "Translations curated from Stanford HAI, MIT Media Lab, Aalto ADictML, NIST/ISO/EU AI Act glossaries")
