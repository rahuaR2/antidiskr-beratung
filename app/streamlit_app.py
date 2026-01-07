import os
import sys
import re
import streamlit as st

# -----------------------------
# Projektpfad setzen (für "from app.main import run")
# -----------------------------
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from app.main import run  # nutzt deine bestehende Pipeline
from app.chains.rag_setup import build_or_load_vectorstore
from app.chains.rag_legal_chain import build_rag_legal_chain

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(page_title="Antidiskriminierungs-Beratung", layout="centered")

# -----------------------------
# Styles
# -----------------------------
st.markdown(
    """
<style>
html, body, .stApp{
  background:
    radial-gradient(1200px 800px at 18% 12%, rgba(56,189,248,0.20), transparent 58%),
    radial-gradient(900px 620px at 88% 18%, rgba(99,102,241,0.18), transparent 55%),
    radial-gradient(900px 700px at 55% 95%, rgba(16,185,129,0.12), transparent 55%),
    linear-gradient(180deg, #070A14 0%, #0B1020 60%, #070A14 100%);
  color: #EAF0FF;
}
header, [data-testid="stHeader"] { background: transparent !important; }
[data-testid="stToolbar"] { visibility: hidden; height: 0px; }
.block-container { padding-top: 1.0rem; padding-bottom: 1.2rem; }

.hero { max-width: 900px; margin: 0.2rem auto 0.8rem auto; text-align: center; }
.hero h1{ margin: 0; font-size: 2.0rem; letter-spacing: 0.02em; color: #EAF0FF; }
.hero p{ margin: 0.35rem 0 0 0; color: rgba(234,240,255,0.80); font-size: 0.98rem; }

.privacy-box{
  max-width: 900px;
  margin: 0.25rem auto 0.6rem auto;
  padding: 0.75rem 0.9rem;
  border-radius: 14px;
  background: rgba(255,255,255,0.06);
  border: 1px solid rgba(56,189,248,0.22);
  color: rgba(234,240,255,0.92);
}
div[data-testid="stCheckbox"] label,
div[data-testid="stCheckbox"] span { color: rgba(234,240,255,0.92) !important; }

.phone {
  max-width: 410px;
  margin: 0.5rem auto 0.25rem auto;
  border-radius: 34px;
  padding: 16px;
  background: rgba(10, 14, 28, 0.60);
  border: 1px solid rgba(255,255,255,0.10);
  box-shadow: 0 30px 90px rgba(0,0,0,0.58);
  position: relative;
}
.phone:before {
  content: "";
  position: absolute;
  inset: -2px;
  border-radius: 36px;
  background: linear-gradient(90deg,
    rgba(56,189,248,0.72),
    rgba(99,102,241,0.64),
    rgba(16,185,129,0.54),
    rgba(56,189,248,0.72)
  );
  z-index: -1;
  filter: blur(0.2px);
}
.phone:after {
  content: "";
  position: absolute;
  inset: -16px;
  border-radius: 48px;
  background: radial-gradient(closest-side, rgba(56,189,248,0.15), transparent);
  z-index: -2;
}
.notch {
  height: 18px;
  width: 160px;
  background: rgba(255,255,255,0.06);
  border: 1px solid rgba(255,255,255,0.08);
  border-radius: 999px;
  margin: 2px auto 10px auto;
}
.screen {
  background: rgba(255,255,255,0.05);
  border: 1px solid rgba(255,255,255,0.10);
  border-radius: 24px;
  padding: 14px 12px 10px 12px;
}
.appname {
  font-size: 0.98rem;
  letter-spacing: 0.03em;
  color: rgba(234,240,255,0.95);
  margin: 0 0 10px 0;
  display: flex;
  align-items: center;
  gap: 8px;
}
.badge {
  font-size: 0.72rem;
  padding: 2px 8px;
  border-radius: 999px;
  border: 1px solid rgba(56,189,248,0.35);
  color: rgba(234,240,255,0.92);
  background: rgba(56,189,248,0.10);
}
.chat { max-height: 58vh; overflow-y: auto; padding-right: 2px; }

.row { display:flex; margin: 10px 0; }
.left { justify-content:flex-start; }
.right { justify-content:flex-end; }

.bubble {
  display: inline-block;
  max-width: 84%;
  padding: 10px 12px;
  border-radius: 16px;
  line-height: 1.55;
  font-size: 0.95rem;
  white-space: pre-wrap;
  word-break: break-word;
}
.sys {
  background: rgba(255,255,255,0.08);
  color: rgba(234,240,255,0.95);
  border: 1px solid rgba(56,189,248,0.22);
  box-shadow: 0 10px 26px rgba(0,0,0,0.25);
}
.usr {
  background: rgba(15, 23, 42, 0.92);
  color: #FFFFFF;
  border: 1px solid rgba(99,102,241,0.22);
  box-shadow: 0 10px 26px rgba(0,0,0,0.28);
}
.role {
  font-size: 0.74rem;
  font-weight: 700;
  opacity: 0.86;
  margin: 0 0 4px 0;
  letter-spacing: 0.02em;
}
.msgtext{ margin: 0; padding: 0; text-indent: 0 !important; }

.controls { display: grid; gap: 8px; margin-top: 10px; }
.stButton>button {
  width: 100%;
  background: linear-gradient(90deg, rgba(15,23,42,0.95), rgba(17,27,51,0.95));
  color: #FFFFFF;
  border-radius: 14px;
  border: 1px solid rgba(56,189,248,0.30);
  padding: 10px 12px;
  transition: all 160ms ease-in-out;
}
.stButton>button:hover {
  transform: translateY(-1px);
  border-color: rgba(56,189,248,0.65);
  box-shadow: 0 10px 26px rgba(0,0,0,0.30);
}
.stButton>button:focus {
  outline: 3px solid rgba(56,189,248,0.35);
  outline-offset: 2px;
}
div[data-testid="stChatInput"] { max-width: 410px; margin: 0 auto 1.6rem auto; }
[data-baseweb="tab-list"] { max-width: 900px; margin: 0 auto; }
</style>
""",
    unsafe_allow_html=True,
)

# -----------------------------
# Mappings
# -----------------------------
CONTEXT_LABELS = {
    "bildung": "Bildung (Schule/Hochschule)",
    "arbeitsmarkt": "Arbeit und Arbeitsplatz",
    "gesundheitswesen": "Gesundheitswesen",
    "polizei_justiz": "Polizei und Justiz",
    "wohnungsmarkt": "Wohnungsmarkt",
    "oeffentlicher_raum": "Öffentlicher Raum",
    "digitale_raeume": "Digitale Räume / Social Media",
    "behoerden_verwaltung": "Behörden und Verwaltung",
    "unklar": "Kontext unklar",
}
DISC_LABELS = {
    "geschlecht": "Geschlecht",
    "rassismus": "Rassistische Diskriminierung",
    "antisemitismus": "Antisemitismus",
    "sexismus_misogynie": "Sexismus / Misogynie",
    "klassismus": "Klassismus",
    "ableismus": "Ableismus",
    "queerfeindlichkeit": "Queerfeindlichkeit",
    "altersdiskriminierung": "Altersdiskriminierung",
    "religionsfeindlichkeit": "Religionsfeindlichkeit",
}
RACISM_LABELS = {
    "anti_schwarz": "anti-Schwarzer Rassismus",
    "antimuslimisch": "antimuslimischer Rassismus",
    "antiasiatisch": "antiasiatischer Rassismus",
    "antislawisch": "antislawischer Rassismus",
    "anti_roma": "Antiziganismus / anti-Roma Rassismus",
    "unspezifisch": "unspezifischer Rassismus",
}

# -----------------------------
# Helpers
# -----------------------------
def sanitize_text(s: str) -> str:
    if not s:
        return s
    replacements = {
        r"\b(n[- ]?wort)\b": "N-Wort",
        r"\b(z[- ]?wort)\b": "Z-Wort",
    }
    out = s
    for pattern, repl in replacements.items():
        out = re.sub(pattern, repl, out, flags=re.IGNORECASE)
    return out

def normalize_content(s: str) -> str:
    if not s:
        return ""
    lines = s.splitlines()
    lines = [ln.lstrip() for ln in lines]
    return "\n".join(lines).strip()

def label_context(value: str) -> str:
    return CONTEXT_LABELS.get(value, value)

def label_disc_list(values) -> str:
    if not values:
        return "—"
    out = []
    for v in values:
        key = getattr(v, "value", str(v))
        out.append(DISC_LABELS.get(key, key))
    return ", ".join(out)

def label_racism_list(values) -> str:
    if not values:
        return "—"
    out = []
    for v in values:
        key = getattr(v, "value", str(v))
        out.append(RACISM_LABELS.get(key, key))
    return ", ".join(out)

def add_message(role: str, title: str, content: str):
    st.session_state.messages.append(
        {
            "role": role,
            "title": title,
            "content": normalize_content(sanitize_text(content)),
        }
    )

def ensure_state():
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "case_output" not in st.session_state:
        st.session_state.case_output = None
    if "analytics_record" not in st.session_state:
        st.session_state.analytics_record = None
    if "consent" not in st.session_state:
        st.session_state.consent = False
    if "last_user_text" not in st.session_state:
        st.session_state.last_user_text = ""

ensure_state()

# -----------------------------
# Cache RAG chain (vectorstore + chain)
# -----------------------------
@st.cache_resource
def get_rag_chain():
    vs = build_or_load_vectorstore()
    return build_rag_legal_chain(vs)

rag_chain = get_rag_chain()

# -----------------------------
# Hero
# -----------------------------
st.markdown(
    """
<div class="hero">
  <h1>Antidiskriminierungs-Beratung</h1>
  <p>Empathischer Erstkontakt · Intersektionale Einordnung · Rechtliche Orientierung </p>
</div>
""",
    unsafe_allow_html=True,
)

tabs = st.tabs(["🫂 Beratung", "📊 Insights & Analyse"])

# ======================================================
# TAB 1
# ======================================================
with tabs[0]:
    st.markdown(
        """
<div class="privacy-box">
<strong>Datenschutz / Transparenz:</strong> Deine Eingaben werden zur Erstellung der Beratung verarbeitet.
Bitte teile keine sensiblen Identifikationsdaten (z. B. Adresse, Telefonnummer).
Anonymisierte Statistik-Ausgaben dienen nur der Projektanalyse.
</div>
""",
        unsafe_allow_html=True,
    )

    st.session_state.consent = st.checkbox(
        "Ich habe die Hinweise zur Datenverarbeitung gelesen und stimme zu.",
        value=st.session_state.consent,
    )

    if len(st.session_state.messages) == 0:
        add_message(
            "system",
            "Beratungshilfe",
            (
                "🫂 Schön, dass du dich meldest.\n"
                "Wenn du Diskriminierung erlebt hast – oder dich für eine andere Person informieren möchtest – "
                "kannst du hier in deinem Tempo schildern, was passiert ist.\n\n"
                "Diese Beratungshilfe unterstützt dich dabei, deine Erfahrung einzuordnen, mögliche "
                "Diskriminierungsformen zu erkennen und erste Orientierung zu bekommen.\n"
                "Du entscheidest selbst, wie weit wir gehen und was für dich im Moment wichtig ist.\n\n"
                "Die Beratung ersetzt keine Rechtsberatung oder Therapie, kann dir aber helfen, Klarheit zu gewinnen "
                "und nächste Schritte besser einschätzen zu können."
            ),
        )

    st.markdown('<div class="phone">', unsafe_allow_html=True)
    st.markdown('<div class="notch"></div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="screen"><div class="appname">Antidiskriminierungs-Beratung <span class="badge">Erstkontakt</span></div>',
        unsafe_allow_html=True,
    )
    st.markdown('<div class="chat">', unsafe_allow_html=True)

    for m in st.session_state.messages:
        is_system = m["role"] == "system"
        row_class = "left" if is_system else "right"
        bubble_class = "sys" if is_system else "usr"
        title = m.get("title", "Beratungshilfe" if is_system else "🗣️ Du")
        content = m.get("content", "")

        st.markdown(
            f"<div class='row {row_class}'>"
            f"<div class='bubble {bubble_class}'>"
            f"<div class='role'>{title}</div>"
            f"<div class='msgtext'>{content}</div>"
            f"</div></div>",
            unsafe_allow_html=True,
        )

    st.markdown("</div>", unsafe_allow_html=True)  # chat

    if st.session_state.case_output is not None:
        co = st.session_state.case_output

        st.markdown('<div class="controls">', unsafe_allow_html=True)

        if st.button("🧭 Einordnung anzeigen"):
            ctx = label_context(getattr(co.context.primary_domain, "value", str(co.context.primary_domain)))
            disc = label_disc_list(co.discrimination_categories)
            racism = label_racism_list(getattr(co, "racism_subtypes", []))
            inter = "Ja" if co.intersectionality.is_intersectional else "Nein"

            msg = (
                "Auf Grundlage deiner Schilderung lassen sich folgende Punkte festhalten:\n\n"
                f"– Der Vorfall fand im Bereich **{ctx}** statt.\n"
                f"– Hinweise auf **{disc}**.\n"
            )
            if racism != "—":
                msg += f"– Differenzierung Rassismus: **{racism}**.\n"
            msg += (
                f"– Intersektionale Hinweise: **{inter}**.\n\n"
                "Diese Einordnung ist keine abschließende Bewertung, sondern eine Orientierungshilfe."
            )
            add_message("system", "Beratungshilfe", msg)
            st.rerun()

        if st.button("🫂 Erste Hilfe"):
            msg = (
                "Danke, dass du das geteilt hast.\n\n"
                "In belastenden Situationen sind Reaktionen wie innere Unruhe, Anspannung, Ohnmacht, Wut oder "
                "Erschöpfung häufig – das ist keine Schwäche, sondern eine verständliche Schutzreaktion.\n\n"
                "Wenn du möchtest, können wir sehr praktisch schauen:\n"
                "– Was brauchst du gerade, um dich etwas stabiler zu fühlen?\n"
                "– Gibt es eine Person oder einen Ort, der dir kurzfristig Sicherheit gibt?"
            )
            add_message("system", "Beratungshilfe", msg)
            st.rerun()

        if st.button("⚖️ Rechtliche Orientierung (AGG)"):
            msg = (
                "Wenn du möchtest, können wir rechtliche Grundlagen als Orientierung anschauen. "
                "Das ersetzt keine individuelle Rechtsberatung.\n\n"
                "**AGG – Orientierung (Bundesrecht):**\n\n"
                f"{sanitize_text(co.legal_assessment.AGG.reasoning)}"
            )
            add_message("system", "Beratungshilfe", msg)
            st.rerun()

        if st.button("⚖️ Rechtliche Orientierung (LADG – Berlin)"):
            msg = (
                "Wenn du möchtest, können wir rechtliche Grundlagen als Orientierung anschauen. "
                "Das ersetzt keine individuelle Rechtsberatung.\n\n"
                "**LADG – Orientierung (Berlin):**\n\n"
                f"{sanitize_text(co.legal_assessment.LADG.reasoning)}\n\n"
                "Hinweis: Das LADG gilt nur im Land Berlin."
            )
            add_message("system", "Beratungshilfe", msg)
            st.rerun()

        # ✅ GG jetzt fallbezogen über RAG
        if st.button("📜 Grundgesetz"):
            base = st.session_state.last_user_text or ""
            gg_query = (
                "Bitte prüfe anhand der Schilderung, welche Artikel des Grundgesetzes (GG) als Orientierung "
                "naheliegend sind. Beziehe dich besonders auf Art. 1 GG und Art. 3 GG, falls passend.\n\n"
                "Gib eine kurze rechtliche Orientierung (keine Rechtsberatung). "
                "Wenn möglich, zitiere wörtlich aus dem GG (nur wenn im Quellenkontext enthalten). "
                "Nenne die Quelle.\n\n"
                f"Schilderung:\n{base}"
            )
            result = rag_chain.invoke({"query": gg_query})
            text = result.get("result", "").strip()

            # Quellen kurz anzeigen (law + source)
            sources = []
            for doc in result.get("source_documents", []) or []:
                law = doc.metadata.get("law", "")
                src = doc.metadata.get("source", "")
                tag = f"{law}:{src}".strip(":")
                if tag and tag not in sources:
                    sources.append(tag)

            if sources:
                text += "\n\nQuellen: " + ", ".join(sources)

            add_message("system", "Beratungshilfe", text)
            st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)  # controls

    st.markdown("</div></div>", unsafe_allow_html=True)  # screen + phone

    if not st.session_state.consent:
        st.info("Bitte bestätige zuerst die Hinweise zur Datenverarbeitung, damit wir starten können.")

    user_text = st.chat_input("Deine Nachricht …", disabled=not st.session_state.consent)

    if user_text:
        st.session_state.last_user_text = user_text
        add_message("user", "🗣️ Du", user_text)

        with st.spinner("Ich schaue mir das kurz an und ordne es behutsam ein …"):
            case_output, analytics_record = run(user_text)

        st.session_state.case_output = case_output
        st.session_state.analytics_record = analytics_record

        ctx = label_context(getattr(case_output.context.primary_domain, "value", str(case_output.context.primary_domain)))
        disc = label_disc_list(case_output.discrimination_categories)

        msg = (
            "Danke, dass du das so beschrieben hast.\n"
            "Ich fasse kurz zusammen, was ich verstanden habe – damit du ergänzen oder korrigieren kannst.\n\n"
            f"Es geht um eine Situation im Bereich **{ctx}**.\n"
            f"Dabei gibt es Hinweise auf **{disc}**.\n\n"
            "Dieses Zusammenfassen dient dazu, Ordnung in eine belastende Erfahrung zu bringen."
        )
        add_message("system", "Beratungshilfe", msg)
        st.rerun()

# ======================================================
# TAB 2
# ======================================================
with tabs[1]:
    st.subheader("Insights & Analyse (Demo / Portfolio)")
    st.write("Dieser Bereich dient der anonymisierten Auswertung und Projekt-Demonstration.")

    if st.session_state.analytics_record is not None:
        st.json(st.session_state.analytics_record.model_dump(), expanded=False)
    else:
        st.info("Nach einer Beratung werden hier anonymisierte Insights angezeigt.")
