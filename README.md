# 📘 AI ShabdKosh — एआई शब्दकोश

Live app: https://ai-dictionary.streamlit.app/

**English → Hindi dictionary of AI, Machine Learning and Data Science technical terms.**
A free, open, Streamlit-powered dictionary that translates and explains technical jargon in simple Hindi —
from core ML terms to the working vocabulary of current AI-safety research papers.

> **580 curated terms · 13 categories · Devanagari + roman pronunciation · Hinglish explanations · examples · related terms**

---

## ✨ Features

| Feature | What it does |
|---|---|
| 🔍 **Smart search** | Search English term, **हिंदी अर्थ**, roman spelling, category or example — ranked + fuzzy suggestions. |
| 📖 **Dictionary view** | Term cards with Hindi meaning, pronunciation, simple Hinglish explanation, example, category and related terms. |
| 🔤 **A–Z Index** | Browse the whole dictionary alphabetically. |
| 🎴 **Flashcards** | Flip cards (English ↔ हिंदी) with shuffle — great for revision. |
| 🧠 **Quiz** | Auto-generated multiple-choice quiz (term → Hindi meaning) with score. |
| 📊 **Stats** | Terms per category, letter distribution, totals. |
| ⭐ **Favourites** | Save words and filter to only your favourites. |
| 🌐 **Bilingual UI** | Switch interface between English and हिंदी. |
| 🔊 **Pronunciation** | Text-to-speech for the term + Hindi meaning (optional, needs `gTTS`). |
| ⬇️ **Export** | Download the whole dictionary (or current filter) as CSV / JSON. |
| 🌅 **Word of the day** | A new term every day. |

---

## 🚀 Run locally

```bash
cd ai-shabdkosh
pip install -r requirements.txt
streamlit run app.py
```

Open http://localhost:8501

> Note: always run with `streamlit run app.py`, **not** `python app.py`.

---

## ☁️ Deploy on Streamlit Community Cloud (free)

1. Push this folder to a **public GitHub repository** (needs `app.py`, `data/`, `requirements.txt`).
2. Go to **https://share.streamlit.io** and sign in with GitHub.
3. Click **New app** → choose repository, branch and the file `app.py`.
4. (Optional) **Advanced settings** → pick Python version.
5. Click **Deploy**. You get a public URL like `https://your-app.streamlit.app`.
6. Every new commit to the branch redeploys the app automatically.

### Docker (optional)

```bash
docker build -t ai-shabdkosh .
docker run -p 8501:8501 ai-shabdkosh
```

---

## 🗂️ Project structure

```
ai-shabdkosh/
├── app.py                    # Streamlit app (all UI + logic)
├── data/
│   └── ai_dictionary.json    # 580 terms — the source of truth
├── requirements.txt
├── Dockerfile
├── .streamlit/
│   └── config.toml           # theme + server settings
└── README.md
```

---

## 📄 Data format

`data/ai_dictionary.json`:

```json
{
  "meta":    { "title": "AI ShabdKosh", "version": "1.2.0", "sources": [...] },
  "categories": { "ml": "Machine Learning (मशीन लर्निंग)", ... },
  "terms": [
    {
      "term": "Overfitting",
      "abbr": "",
      "hindi": "अति-अनुकूलन (ओवरफ़िटिंग)",
      "roman": "ati-anukoolan",
      "category": "ml",
      "simple": "Training data ratt lena, naye data par fail hona.",
      "example": "Model ne training data yaad kar liya, test par galat jawab diya.",
      "related": ["Underfitting", "Regularization", "Generalization"]
    }
  ]
}
```

**Add a word:** append an object in the same format (keep `term` unique) and the app picks it up on the next load.

---

## 📚 Sources & research used

This dictionary was built after reviewing AI terminology references and glossaries across the web:

- **Stanford HAI — AI Definitions** — authoritative, short definitions for core concepts.
- **MIT Media Lab — AI Glossary/Dictionary** — curated conceptual definitions.
- **Aalto Dictionary of Machine Learning (ADictML)** — 567-term multilingual ML glossary (structure + coverage model).
- **openl-translate/ai-dictionary (GitHub)** — common AI terms with pronunciation and definitions.
- **BuildFastWithAI — AI Terms in Hindi** — Hindi (Devanagari) + Hinglish explanations and office/business context.
- **NIST AI RMF, ISO/IEC 22989, EU AI Act** terminology — AI safety, risk and governance terms.
- **AI-safety research literature (arXiv cs.CY / cs.LG, Anthropic, OpenAI, DeepMind, ARC, METR)** — the vocabulary actually used in safety papers: misalignment, reward misspecification, ELK, debate, model organisms, alignment tax, elicitation, uplift, capability thresholds, refusal directions, sparse autoencoders, RLAIF, and more.
- **Frontier safety policies (RSP / FSF / Preparedness, NIST AI RMF, EU AI Act)** — system cards, threat models, AI audit, AI assurance, compute governance and incident response.
- **arXiv / ACL / NeurIPS–ICML author guidelines** — research-paper vocabulary: abstract, methodology, ablation study, effect size, statistical significance, preregistration.
- **CNET / University of North Texas AI glossaries** — plain-language definitions for modern terms (agents, MCP, evals, vibe coding, etc.).
- **Streamlit docs & deployment guides** — UI/UX best practices and Community Cloud / Docker deployment.

---

## 🛠️ Tech stack

- **Streamlit** — web UI
- **Python** — data handling (`json`, `csv`, `pandas`)
- **gTTS** (optional) — pronunciation audio

No database, no API keys, no build step. Everything is static JSON.

---

## 🤝 Contribute

Found a missing term or a better Hindi translation? Open an issue or a pull request — or simply edit `data/ai_dictionary.json`.

---

## 📜 License

This project is released under the **MIT License** — Copyright (c) 2026 Rohit Singh Rajput.
Content and code are free to use and adapt for learning. Please credit the sources listed above.
