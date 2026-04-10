# ============================================================
#  app.py  –  Interface Streamlit MedChain — UI Premium
# ============================================================
#  Pour lancer : streamlit run app.py
# ============================================================

import streamlit as st
from blockchain import (
    ajouter_dossier,
    verifier_dossier,
    verifier_chaine,
    obtenir_dossiers,
    obtenir_chaine_complete,
    reinitialiser_chaine,
    detecter_falsification,
    calculer_hash,
)

# ----------------------------------------------------------
#  CONFIGURATION
# ----------------------------------------------------------
st.set_page_config(
    page_title="MedChain",
    page_icon="⬡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ----------------------------------------------------------
#  CSS PREMIUM — Dark medical luxury
# ----------------------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@300;400;500&family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');

:root {
    --bg:      #080C10;
    --bg2:     #0E1419;
    --bg3:     #141C24;
    --bg4:     #1A2535;
    --border:  rgba(255,255,255,0.07);
    --border2: rgba(255,255,255,0.13);
    --accent:  #E8F4F8;
    --accent2: #7DB8CC;
    --accent3: #2A6A84;
    --pulse:   #3ECFCF;
    --danger:  #FF5A5A;
    --success: #3ECFCF;
    --text:    #D4E4EC;
    --text2:   #7A9BAD;
    --text3:   #3D5A6A;
    --mono:    'DM Mono', monospace;
    --sans:    'DM Sans', sans-serif;
    --display: 'Syne', sans-serif;
}

.stApp {
    background-color: var(--bg) !important;
    font-family: var(--sans) !important;
}
.stApp::before {
    content: '';
    position: fixed; inset: 0;
    background-image:
        linear-gradient(rgba(62,207,207,0.013) 1px, transparent 1px),
        linear-gradient(90deg, rgba(62,207,207,0.013) 1px, transparent 1px);
    background-size: 48px 48px;
    pointer-events: none; z-index: 0;
}

/* Texte global */
.stApp > div,
[data-testid="stAppViewContainer"],
[data-testid="stVerticalBlock"],
[data-testid="stHorizontalBlock"],
[data-testid="column"],
.stMarkdown, .stMarkdown p, .stMarkdown li,
.stMarkdown h1, .stMarkdown h2, .stMarkdown h3,
.stMarkdown h4, .stMarkdown h5, .stMarkdown h6,
[data-testid="stText"] {
    color: var(--text) !important;
    font-family: var(--sans) !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: var(--bg2) !important;
    border-right: 1px solid var(--border2) !important;
}
section[data-testid="stSidebar"] > div { padding-top: 2rem !important; }
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] div,
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: var(--text) !important;
    font-family: var(--sans) !important;
}

/* Radio */
.stRadio > div { gap: 3px !important; }
.stRadio > div label {
    color: var(--text2) !important;
    font-size: 0.86rem !important;
    font-family: var(--mono) !important;
    padding: 0.52rem 0.9rem !important;
    border-radius: 6px !important;
    border: 1px solid transparent !important;
    transition: all 0.18s !important;
    letter-spacing: 0.01em !important;
}
.stRadio > div label:hover {
    color: var(--text) !important;
    background: var(--bg3) !important;
    border-color: var(--border2) !important;
}

/* Labels */
.stTextInput label, .stNumberInput label,
.stSelectbox label, .stSlider label,
.stCheckbox label, .stTextArea label {
    color: var(--text2) !important;
    font-size: 0.72rem !important;
    font-family: var(--mono) !important;
    text-transform: uppercase !important;
    letter-spacing: 0.09em !important;
    font-weight: 500 !important;
}

/* Inputs */
.stTextInput > div > div > input,
.stNumberInput > div > div > input,
.stTextArea > div > div > textarea {
    background-color: var(--bg3) !important;
    color: var(--text) !important;
    border: 1px solid var(--border2) !important;
    border-radius: 8px !important;
    font-family: var(--sans) !important;
    font-size: 0.9rem !important;
    transition: border-color 0.18s !important;
}
.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: var(--pulse) !important;
    box-shadow: 0 0 0 3px rgba(62,207,207,0.07) !important;
}
.stTextInput > div > div > input::placeholder,
.stTextArea > div > div > textarea::placeholder {
    color: var(--text3) !important;
}

/* Selectbox */
[data-baseweb="select"] > div {
    background-color: var(--bg3) !important;
    border: 1px solid var(--border2) !important;
    border-radius: 8px !important;
}
[data-baseweb="select"] span,
[data-baseweb="select"] div { color: var(--text) !important; }
[data-baseweb="popover"], [data-baseweb="popover"] *,
[role="listbox"] {
    background-color: var(--bg3) !important;
    border: 1px solid var(--border2) !important;
}
[role="option"] { color: var(--text) !important; }
[role="option"]:hover, [role="option"]:hover * {
    background-color: var(--bg4) !important;
    color: var(--pulse) !important;
}

/* Boutons */
.stButton > button,
.stFormSubmitButton > button {
    background: transparent !important;
    color: var(--pulse) !important;
    border: 1px solid rgba(62,207,207,0.35) !important;
    border-radius: 8px !important;
    font-family: var(--mono) !important;
    font-size: 0.8rem !important;
    font-weight: 500 !important;
    letter-spacing: 0.07em !important;
    padding: 0.6rem 1.6rem !important;
    transition: all 0.18s !important;
    text-transform: uppercase !important;
}
.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: rgba(62,207,207,0.09) !important;
    border-color: var(--pulse) !important;
    box-shadow: 0 0 18px rgba(62,207,207,0.14) !important;
}
.stButton > button *, .stFormSubmitButton > button * {
    color: var(--pulse) !important;
}

/* Métriques */
[data-testid="stMetric"] {
    background: var(--bg3) !important;
    border: 1px solid var(--border2) !important;
    border-radius: 10px !important;
    padding: 1rem 1.2rem !important;
}
[data-testid="stMetricLabel"] {
    color: var(--text2) !important;
    font-family: var(--mono) !important;
    font-size: 0.7rem !important;
    text-transform: uppercase !important;
    letter-spacing: 0.08em !important;
}
[data-testid="stMetricValue"] {
    color: var(--text) !important;
    font-family: var(--display) !important;
    font-size: 1.3rem !important;
}

/* Expander */
.streamlit-expanderHeader, [data-testid="stExpander"] summary {
    background: var(--bg3) !important;
    color: var(--text2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    font-family: var(--mono) !important;
    font-size: 0.76rem !important;
    letter-spacing: 0.05em !important;
}
.streamlit-expanderHeader *,
[data-testid="stExpander"] summary * { color: var(--text2) !important; }
.streamlit-expanderContent,
[data-testid="stExpander"] > div:last-child {
    background: var(--bg2) !important;
    border: 1px solid var(--border) !important;
    border-top: none !important;
    border-radius: 0 0 8px 8px !important;
}

/* Alertes */
div[data-testid="stAlert"] {
    border-radius: 8px !important;
    border: 1px solid var(--border2) !important;
    background: var(--bg3) !important;
}
div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span,
div[data-testid="stAlert"] div { color: var(--text) !important; }

/* JSON */
[data-testid="stJson"], [data-testid="stJson"] *,
.react-json-view, .react-json-view * {
    background-color: var(--bg2) !important;
    color: var(--text) !important;
    font-family: var(--mono) !important;
    font-size: 0.78rem !important;
}

/* Checkbox */
.stCheckbox label { color: var(--text2) !important; }

/* ── Composants custom ── */
.sep {
    border: none; height: 1px;
    background: linear-gradient(90deg, transparent, var(--border2), transparent);
    margin: 1.5rem 0;
}

.mc-header {
    display: flex; align-items: center; gap: 1.2rem;
    padding: 1.6rem 0 1rem;
}
.mc-logo {
    width: 50px; height: 50px;
    background: var(--bg3);
    border: 1px solid rgba(62,207,207,0.25);
    border-radius: 14px;
    display: flex; align-items: center; justify-content: center;
    font-size: 1.5rem;
}
.mc-title {
    font-family: var(--display) !important;
    font-size: 2.2rem !important; font-weight: 800 !important;
    color: var(--accent) !important; letter-spacing: -0.02em !important;
    line-height: 1 !important; margin: 0 !important;
}
.mc-subtitle {
    font-family: var(--mono) !important; font-size: 0.72rem !important;
    color: var(--text3) !important; letter-spacing: 0.1em !important;
    text-transform: uppercase !important; margin-top: 0.25rem !important;
}

.mc-section-title {
    font-family: var(--display) !important; font-size: 1.45rem !important;
    font-weight: 700 !important; color: var(--accent) !important;
    letter-spacing: -0.01em !important; margin-bottom: 0.2rem !important;
}
.mc-section-sub {
    font-family: var(--mono) !important; font-size: 0.7rem !important;
    color: var(--text3) !important; letter-spacing: 0.09em !important;
    margin-bottom: 0.6rem !important; text-transform: uppercase !important;
}

.mc-card {
    background: var(--bg2); border: 1px solid var(--border);
    border-radius: 12px; padding: 1.3rem 1.5rem; margin-bottom: 0.7rem;
    transition: border-color 0.2s, background 0.2s;
    position: relative; overflow: hidden;
}
.mc-card::before {
    content: ''; position: absolute;
    left: 0; top: 0; bottom: 0; width: 3px;
    background: var(--accent3); border-radius: 3px 0 0 3px;
    transition: background 0.2s;
}
.mc-card:hover { border-color: var(--border2); background: var(--bg3); }
.mc-card:hover::before { background: var(--pulse); }
.mc-card * { color: var(--text) !important; }
.mc-card-name {
    font-family: var(--display) !important; font-size: 1rem !important;
    font-weight: 700 !important; color: var(--accent) !important;
}
.mc-card-meta {
    font-family: var(--mono) !important; font-size: 0.72rem !important;
    color: var(--text2) !important; margin-top: 0.35rem !important;
    letter-spacing: 0.03em !important;
}
.mc-tag {
    display: inline-block; padding: 2px 10px; border-radius: 20px;
    background: rgba(62,207,207,0.08); border: 1px solid rgba(62,207,207,0.18);
    font-family: var(--mono) !important; font-size: 0.68rem !important;
    color: var(--pulse) !important; letter-spacing: 0.05em;
}

.mc-bloc {
    background: var(--bg2); border: 1px solid var(--border);
    border-radius: 10px; padding: 1.2rem 1.4rem; margin-bottom: 0.5rem;
}
.mc-bloc * { color: var(--text) !important; }
.mc-bloc-title {
    font-family: var(--display) !important; font-size: 0.88rem !important;
    font-weight: 700 !important; color: var(--accent) !important;
    margin-bottom: 0.7rem !important;
}
.mc-bloc-row {
    display: flex; gap: 0.6rem; margin-bottom: 0.3rem; align-items: flex-start;
}
.mc-bloc-label {
    color: var(--text3) !important; font-family: var(--mono) !important;
    font-size: 0.68rem !important; min-width: 90px;
    text-transform: uppercase; letter-spacing: 0.07em; padding-top: 2px;
}
.mc-bloc-value { color: var(--text2) !important; font-size: 0.82rem !important; word-break: break-all; }
.mc-hash {
    font-family: var(--mono) !important; font-size: 0.7rem !important;
    color: var(--pulse) !important; word-break: break-all !important;
}
.mc-arrow {
    text-align: center; color: var(--text3) !important;
    font-size: 1rem !important; margin: 0.2rem 0 !important;
    letter-spacing: 0.2em; font-family: var(--mono) !important;
}

.hash-box {
    font-family: var(--mono) !important; font-size: 0.7rem !important;
    color: var(--pulse) !important;
    background: rgba(62,207,207,0.06) !important;
    border: 1px solid rgba(62,207,207,0.18) !important;
    padding: 0.28rem 0.65rem !important; border-radius: 6px !important;
    word-break: break-all !important; display: inline-block !important;
    max-width: 100% !important; letter-spacing: 0.02em !important;
}

.badge-ok {
    background: rgba(62,207,207,0.06);
    border: 1px solid rgba(62,207,207,0.3);
    color: var(--pulse) !important;
    padding: 0.85rem 1.5rem; border-radius: 10px;
    font-family: var(--mono) !important; font-weight: 500 !important;
    font-size: 0.82rem !important; letter-spacing: 0.04em !important;
    display: block; text-align: center; margin: 0.8rem 0;
}
.badge-ko {
    background: rgba(255,90,90,0.06);
    border: 1px solid rgba(255,90,90,0.3);
    color: var(--danger) !important;
    padding: 0.85rem 1.5rem; border-radius: 10px;
    font-family: var(--mono) !important; font-weight: 500 !important;
    font-size: 0.82rem !important; letter-spacing: 0.04em !important;
    display: block; text-align: center; margin: 0.8rem 0;
}

.tamper-cell {
    flex: 1; min-width: 180px;
    background: var(--bg3); border: 1px solid var(--border);
    border-radius: 10px; padding: 0.9rem 1.1rem;
}
.tamper-cell * { color: var(--text) !important; }
.tamper-cell.original { border-color: rgba(62,207,207,0.28); background: rgba(62,207,207,0.04); }
.tamper-cell.changed  { border-color: rgba(255,90,90,0.28);  background: rgba(255,90,90,0.04); }
.t-lbl-ok { font-size:.7rem; color:var(--pulse) !important; font-family:var(--mono) !important; letter-spacing:.06em; text-transform:uppercase; font-weight:600; margin-bottom:.4rem; }
.t-lbl-ko { font-size:.7rem; color:var(--danger) !important; font-family:var(--mono) !important; letter-spacing:.06em; text-transform:uppercase; font-weight:600; margin-bottom:.4rem; }
.t-val    { font-size:.92rem; font-weight:700; color:var(--text) !important; }

.mc-stat {
    background: var(--bg3); border: 1px solid var(--border);
    border-radius: 8px; padding: 0.65rem 1rem; margin-bottom: 0.45rem;
    display: flex; justify-content: space-between; align-items: center;
}
.mc-stat-lbl { font-family:var(--mono) !important; font-size:0.68rem !important; color:var(--text3) !important; letter-spacing:.06em; text-transform:uppercase; }
.mc-stat-val { font-family:var(--display) !important; font-size:0.95rem !important; color:var(--accent) !important; font-weight:700; }
.mc-stat-ok  { font-family:var(--mono) !important; font-size:0.72rem !important; color:var(--pulse) !important; }
.mc-stat-ko  { font-family:var(--mono) !important; font-size:0.72rem !important; color:var(--danger) !important; }

.mc-feature {
    background: var(--bg2); border: 1px solid var(--border);
    border-radius: 14px; padding: 1.7rem 1.5rem; min-height: 175px;
    transition: border-color 0.22s, box-shadow 0.22s;
    position: relative; overflow: hidden;
}
.mc-feature:hover {
    border-color: rgba(62,207,207,0.22);
    box-shadow: 0 8px 36px rgba(0,0,0,0.35);
}
.mc-feature::after {
    content: ''; position: absolute; bottom:0; right:0;
    width:80px; height:80px;
    background: radial-gradient(circle at 100% 100%, rgba(62,207,207,0.055), transparent 70%);
}
.mc-feature-icon { font-size:1.5rem; margin-bottom:.9rem; display:block; }
.mc-feature-title { font-family:var(--display) !important; font-size:.95rem !important; font-weight:700 !important; color:var(--accent) !important; margin-bottom:.45rem !important; }
.mc-feature-text  { font-size:.82rem !important; color:var(--text2) !important; line-height:1.55 !important; }

.mc-footer {
    text-align:center; font-family:var(--mono) !important; font-size:0.68rem !important;
    color:var(--text3) !important; letter-spacing:0.09em !important;
    padding:1.5rem 0 0.5rem !important; text-transform:uppercase !important;
}

#MainMenu { visibility: hidden; }
footer    { visibility: hidden; }
[data-testid="stHeader"] { background: transparent !important; }
</style>
""", unsafe_allow_html=True)


# ----------------------------------------------------------
#  HELPERS
# ----------------------------------------------------------
def hash_disp(h):
    return f'<span class="hash-box">{h}</span>'

def sep():
    st.markdown('<hr class="sep">', unsafe_allow_html=True)

def badge(ok, msg):
    st.markdown(f'<div class="{"badge-ok" if ok else "badge-ko"}">{msg}</div>', unsafe_allow_html=True)

def section(titre, sous=""):
    st.markdown(f'<div class="mc-section-title">{titre}</div>', unsafe_allow_html=True)
    if sous:
        st.markdown(f'<div class="mc-section-sub">{sous}</div>', unsafe_allow_html=True)


# ----------------------------------------------------------
#  EN-TÊTE
# ----------------------------------------------------------
st.markdown("""
<div class="mc-header">
    <div class="mc-logo">⬡</div>
    <div>
        <div class="mc-title">MedChain</div>
        <div class="mc-subtitle">Archivage médical sécurisé par blockchain</div>
    </div>
</div>
""", unsafe_allow_html=True)
sep()


# ----------------------------------------------------------
#  SIDEBAR
# ----------------------------------------------------------
with st.sidebar:
    st.markdown('<div style="font-family:\'Syne\',sans-serif;font-size:1rem;font-weight:700;color:#D4E4EC;padding:0 0.5rem 1rem;letter-spacing:-0.01em;">Navigation</div>', unsafe_allow_html=True)

    page = st.radio("nav", options=[
        "⬡  Accueil",
        "+  Ajouter un Dossier",
        "≡  Liste des Dossiers",
        "○  Vérifier un Dossier",
        "◈  Détecter une Falsification",
        "◻  Voir les Blocs",
        "✓  Vérifier la Chaîne",
        "↺  Réinitialiser",
    ], label_visibility="collapsed")

    sep()
    _dossiers = obtenir_dossiers()
    _chaine   = obtenir_chaine_complete()
    _valide, _ = verifier_chaine()

    st.markdown(f"""
    <div class="mc-stat"><span class="mc-stat-lbl">Blocs</span><span class="mc-stat-val">{len(_chaine)}</span></div>
    <div class="mc-stat"><span class="mc-stat-lbl">Patients</span><span class="mc-stat-val">{len(_dossiers)}</span></div>
    <div class="mc-stat"><span class="mc-stat-lbl">Intégrité</span><span class="{'mc-stat-ok' if _valide else 'mc-stat-ko'}">{'● Intègre' if _valide else '● Altérée'}</span></div>
    """, unsafe_allow_html=True)


# ===========================================================
#  PAGE 1 – ACCUEIL
# ===========================================================
if "Accueil" in page:
    c1, c2, c3 = st.columns(3)
    for col, icon, titre, txt in [
        (c1, "⬡", "Blockchain médicale", "Chaque dossier patient est encapsulé dans un bloc lié cryptographiquement au précédent."),
        (c2, "◈", "Empreinte SHA-256",   "Hash unique infalsifiable. Le moindre changement de donnée invalide l'empreinte."),
        (c3, "◻", "Détection d'altération", "Modifiez un diagnostic ou traitement : détection instantanée par comparaison de hash."),
    ]:
        with col:
            st.markdown(f'<div class="mc-feature"><span class="mc-feature-icon">{icon}</span><div class="mc-feature-title">{titre}</div><div class="mc-feature-text">{txt}</div></div>', unsafe_allow_html=True)

    sep()
    section("Comment ça marche ?")
    cols = st.columns(4)
    for col, (num, titre, desc) in zip(cols, [
        ("01", "Enregistrement", "Ajoutez un dossier patient — encapsulé dans un bloc blockchain."),
        ("02", "Hachage",        "Toutes les données sont transformées en hash SHA-256 unique."),
        ("03", "Chaînage",       "Chaque bloc intègre le hash du précédent — chaîne inviolable."),
        ("04", "Audit",          "Modifiez une donnée → hash différent → falsification détectée."),
    ]):
        with col:
            st.markdown(f"""
            <div style="padding:1.2rem;background:var(--bg2);border:1px solid var(--border);border-radius:10px;height:100%;">
                <div style="font-family:'DM Mono',monospace;font-size:0.62rem;color:var(--text3);letter-spacing:.12em;text-transform:uppercase;margin-bottom:.55rem;">{num}</div>
                <div style="font-family:'Syne',sans-serif;font-size:0.88rem;font-weight:700;color:var(--accent);margin-bottom:.45rem;">{titre}</div>
                <div style="font-size:0.78rem;color:var(--text2);line-height:1.5;">{desc}</div>
            </div>""", unsafe_allow_html=True)

    sep()
    st.markdown('<div class="mc-section-sub" style="text-align:center;">Utilisez la navigation à gauche pour commencer</div>', unsafe_allow_html=True)


# ===========================================================
#  PAGE 2 – AJOUTER
# ===========================================================
elif "Ajouter" in page:
    section("Nouveau dossier patient", "Enregistrement blockchain")
    sep()

    with st.form("form_ajout"):
        col_a, col_b = st.columns(2)
        with col_a:
            nom            = st.text_input("Nom complet",          placeholder="Mohamed Alami")
            date_naissance = st.text_input("Date de naissance",    placeholder="15/03/1990")
            groupe_sanguin = st.selectbox("Groupe sanguin",        ["A+","A-","B+","B-","AB+","AB-","O+","O-"])
            medecin        = st.text_input("Médecin traitant",     placeholder="Dr. Benali")
        with col_b:
            diagnostic = st.text_input("Diagnostic",               placeholder="Hypertension artérielle")
            traitement = st.text_input("Traitement prescrit",      placeholder="Amlodipine 5mg")
            notes      = st.text_area("Notes complémentaires",     placeholder="Observations, allergies, antécédents...", height=128)

        st.markdown("")
        soumettre = st.form_submit_button("→  Enregistrer dans la blockchain", use_container_width=True)

    if soumettre:
        if not nom.strip() or not diagnostic.strip() or not medecin.strip():
            st.error("Champs requis : nom, médecin, diagnostic.")
        else:
            bloc = ajouter_dossier(nom.strip(), date_naissance.strip(), groupe_sanguin,
                                   medecin.strip(), diagnostic.strip(), traitement.strip(), notes.strip())
            st.markdown(f"""
            <div style="background:rgba(62,207,207,0.05);border:1px solid rgba(62,207,207,0.2);
                        border-radius:10px;padding:1.4rem 1.6rem;margin-top:1rem;">
                <div style="font-family:'DM Mono',monospace;font-size:.68rem;color:var(--pulse);
                             letter-spacing:.1em;text-transform:uppercase;margin-bottom:.5rem;">
                    Bloc #{bloc['index']} enregistré
                </div>
                <div style="font-family:'Syne',sans-serif;font-size:1.05rem;font-weight:700;
                             color:var(--accent);margin-bottom:.8rem;">
                    {nom} — {diagnostic}
                </div>
                <div style="font-family:'DM Mono',monospace;font-size:.68rem;color:var(--text3);
                             text-transform:uppercase;letter-spacing:.08em;margin-bottom:.35rem;">
                    Hash SHA-256
                </div>
                {hash_disp(bloc['hash'])}
                <div style="font-family:'DM Mono',monospace;font-size:.68rem;color:var(--text3);
                             margin-top:.8rem;letter-spacing:.04em;">
                    Conservez ce hash pour vérifier l'authenticité du dossier.
                </div>
            </div>""", unsafe_allow_html=True)
            with st.expander("Voir le bloc JSON complet"):
                st.json(bloc)


# ===========================================================
#  PAGE 3 – LISTE
# ===========================================================
elif "Liste" in page:
    dossiers = obtenir_dossiers()
    section(f"{len(dossiers)} dossier(s)", "Registre blockchain")
    sep()

    if not dossiers:
        st.markdown('<div style="text-align:center;padding:3rem;color:var(--text3);font-family:\'DM Mono\',monospace;font-size:.78rem;letter-spacing:.07em;">AUCUN DOSSIER — Ajoutez-en via la navigation</div>', unsafe_allow_html=True)
    else:
        for bloc in dossiers:
            d = bloc["donnees"]
            st.markdown(f"""
            <div class="mc-card">
                <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:1rem;flex-wrap:wrap;">
                    <div>
                        <div class="mc-card-name">{d['nom']}</div>
                        <div class="mc-card-meta">{d['date_naissance']} &nbsp;·&nbsp; {d['groupe_sanguin']} &nbsp;·&nbsp; {d['medecin']}</div>
                    </div>
                    <span class="mc-tag">Bloc #{bloc['index']}</span>
                </div>
                <div style="margin-top:.65rem;font-size:.85rem;color:var(--text);">
                    <span style="color:var(--text3);font-family:'DM Mono',monospace;font-size:.68rem;text-transform:uppercase;letter-spacing:.07em;">Diagnostic &nbsp;</span>
                    {d['diagnostic']}
                    {"&nbsp;·&nbsp;<span style='color:var(--text2);'>" + d['traitement'] + "</span>" if d.get('traitement') else ""}
                </div>
                <div style="margin-top:.75rem;display:flex;align-items:center;gap:.5rem;flex-wrap:wrap;">
                    <span style="font-family:'DM Mono',monospace;font-size:.65rem;color:var(--text3);text-transform:uppercase;letter-spacing:.07em;">Hash</span>
                    {hash_disp(bloc['hash'][:48] + '…')}
                </div>
                <div style="font-family:'DM Mono',monospace;font-size:.65rem;color:var(--text3);margin-top:.45rem;letter-spacing:.03em;">{bloc['horodatage']}</div>
            </div>""", unsafe_allow_html=True)


# ===========================================================
#  PAGE 4 – VÉRIFIER
# ===========================================================
elif "Vérifier un" in page:
    section("Vérifier un dossier", "Authentification par hash")
    sep()

    hash_input = st.text_input("Hash SHA-256 du dossier", placeholder="64 caractères hexadécimaux…", max_chars=64)
    if st.button("→  Vérifier l'authenticité", use_container_width=True):
        if len(hash_input.strip()) != 64:
            badge(False, "Hash invalide — 64 caractères requis")
        else:
            bloc = verifier_dossier(hash_input.strip())
            if bloc is None:
                badge(False, "Dossier introuvable — Hash non reconnu ou document falsifié")
            else:
                badge(True, "Dossier authentique — Hash vérifié dans la blockchain")
                sep()
                d = bloc["donnees"]
                c1, c2, c3 = st.columns(3)
                c1.metric("Patient",       d["nom"])
                c2.metric("Diagnostic",    d["diagnostic"])
                c3.metric("Groupe sanguin",d["groupe_sanguin"])
                c1.metric("Naissance",     d["date_naissance"])
                c2.metric("Médecin",       d["medecin"])
                c3.metric("Traitement",    d["traitement"] or "—")
                if d.get("notes"):
                    st.markdown(f'<div style="font-family:\'DM Mono\',monospace;font-size:.75rem;color:var(--text2);margin-top:.5rem;">{d["notes"]}</div>', unsafe_allow_html=True)
                sep()
                st.markdown(f'<div style="font-family:\'DM Mono\',monospace;font-size:.7rem;color:var(--text3);">Bloc #{bloc["index"]} · {bloc["horodatage"]}</div>', unsafe_allow_html=True)
                with st.expander("Voir le bloc JSON complet"):
                    st.json(bloc)


# ===========================================================
#  PAGE 5 – FALSIFICATION
# ===========================================================
elif "Falsification" in page:
    section("Simulation de falsification", "Détection d'altération")
    sep()

    dossiers = obtenir_dossiers()
    if not dossiers:
        st.markdown('<div style="font-family:\'DM Mono\',monospace;font-size:.8rem;color:var(--text3);">Aucun dossier enregistré.</div>', unsafe_allow_html=True)
    else:
        options  = {f"Bloc #{b['index']} — {b['donnees']['nom']} · {b['donnees']['diagnostic']}": b for b in dossiers}
        choix    = st.selectbox("Dossier à tester", list(options.keys()))
        bloc_ref = options[choix]
        d_orig   = bloc_ref["donnees"]
        sep()
        st.markdown('<div style="font-family:\'DM Mono\',monospace;font-size:.7rem;color:var(--text3);text-transform:uppercase;letter-spacing:.08em;margin-bottom:.8rem;">Modifier les données pour simuler une falsification</div>', unsafe_allow_html=True)

        col_a, col_b = st.columns(2)
        with col_a:
            new_nom        = st.text_input("Nom",            value=d_orig["nom"])
            new_naissance  = st.text_input("Date naissance", value=d_orig["date_naissance"])
            new_groupe     = st.selectbox("Groupe sanguin",  ["A+","A-","B+","B-","AB+","AB-","O+","O-"],
                                          index=["A+","A-","B+","B-","AB+","AB-","O+","O-"].index(
                                              d_orig["groupe_sanguin"]) if d_orig["groupe_sanguin"] in
                                              ["A+","A-","B+","B-","AB+","AB-","O+","O-"] else 0)
            new_medecin    = st.text_input("Médecin",        value=d_orig["medecin"])
        with col_b:
            new_diagnostic = st.text_input("Diagnostic",     value=d_orig["diagnostic"])
            new_traitement = st.text_input("Traitement",     value=d_orig["traitement"])
            new_notes      = st.text_area("Notes",           value=d_orig.get("notes",""), height=100)

        donnees_modifiees = {
            "nom": new_nom.strip(), "date_naissance": new_naissance.strip(),
            "groupe_sanguin": new_groupe, "medecin": new_medecin.strip(),
            "diagnostic": new_diagnostic.strip(), "traitement": new_traitement.strip(),
            "notes": new_notes.strip(),
        }
        sep()
        if st.button("→  Analyser l'intégrité", use_container_width=True):
            res = detecter_falsification(bloc_ref["index"], donnees_modifiees)
            if res is None:
                st.error("Bloc introuvable.")
            else:
                badge(not res["falsifie"],
                      "Aucune modification — données identiques à l'original" if not res["falsifie"]
                      else "Falsification détectée — les données ont été altérées")

                if res["champs_modifies"]:
                    sep()
                    st.markdown('<div style="font-family:\'DM Mono\',monospace;font-size:.7rem;color:var(--text3);text-transform:uppercase;letter-spacing:.08em;margin-bottom:.7rem;">Champs modifiés</div>', unsafe_allow_html=True)
                    for champ in res["champs_modifies"]:
                        nom_ch = champ["champ"].replace("_"," ").upper()
                        st.markdown(f"""
                        <div style="display:flex;gap:.7rem;margin-bottom:.55rem;flex-wrap:wrap;align-items:stretch;">
                            <div class="tamper-cell original" style="flex:1;min-width:160px;">
                                <div class="t-lbl-ok">Original · {nom_ch}</div>
                                <div class="t-val">{champ['original']}</div>
                            </div>
                            <div style="display:flex;align-items:center;color:var(--text3);font-size:.9rem;">→</div>
                            <div class="tamper-cell changed" style="flex:1;min-width:160px;">
                                <div class="t-lbl-ko">Falsifié · {nom_ch}</div>
                                <div class="t-val">{champ['falsifie']}</div>
                            </div>
                        </div>""", unsafe_allow_html=True)

                sep()
                st.markdown('<div style="font-family:\'DM Mono\',monospace;font-size:.7rem;color:var(--text3);text-transform:uppercase;letter-spacing:.08em;margin-bottom:.7rem;">Comparaison des empreintes</div>', unsafe_allow_html=True)
                hc1, hc2 = st.columns(2)
                with hc1:
                    st.markdown('<div class="tamper-cell original" style="padding:.9rem;border-radius:10px;"><div class="t-lbl-ok">Hash original stocké</div>', unsafe_allow_html=True)
                    st.markdown(hash_disp(res["hash_original"]), unsafe_allow_html=True)
                    st.markdown('</div>', unsafe_allow_html=True)
                with hc2:
                    cl  = "changed" if res["falsifie"] else "original"
                    lbl_cls = "t-lbl-ko" if res["falsifie"] else "t-lbl-ok"
                    lb  = "Hash recalculé (altéré)" if res["falsifie"] else "Hash recalculé (identique)"
                    st.markdown(f'<div class="tamper-cell {cl}" style="padding:.9rem;border-radius:10px;"><div class="{lbl_cls}">{lb}</div>', unsafe_allow_html=True)
                    st.markdown(hash_disp(res["hash_falsifie"]), unsafe_allow_html=True)
                    st.markdown('</div>', unsafe_allow_html=True)


# ===========================================================
#  PAGE 6 – BLOCS
# ===========================================================
elif "Blocs" in page:
    chaine = obtenir_chaine_complete()
    section(f"Blockchain — {len(chaine)} bloc(s)", "Visualisation de la chaîne")
    sep()

    for i, bloc in enumerate(chaine):
        label   = "Bloc Genèse" if bloc["index"] == 0 else f"Bloc #{bloc['index']}"
        contenu = bloc["donnees"].get("message","") if bloc["index"] == 0 \
                  else f"{bloc['donnees']['nom']} — {bloc['donnees']['diagnostic']}"
        st.markdown(f"""
        <div class="mc-bloc">
            <div class="mc-bloc-title">{label}</div>
            <div class="mc-bloc-row"><span class="mc-bloc-label">Données</span><span class="mc-bloc-value">{contenu}</span></div>
            <div class="mc-bloc-row"><span class="mc-bloc-label">Hash</span><span class="mc-hash">{bloc['hash']}</span></div>
            <div class="mc-bloc-row"><span class="mc-bloc-label">Hash préc.</span><span class="mc-hash" style="color:var(--text3) !important;">{bloc['hash_precedent']}</span></div>
            <div class="mc-bloc-row"><span class="mc-bloc-label">Horodatage</span><span class="mc-bloc-value" style="color:var(--text3) !important;font-size:.68rem;">{bloc['horodatage']}</span></div>
        </div>""", unsafe_allow_html=True)
        if i < len(chaine) - 1:
            st.markdown('<div class="mc-arrow">↓</div>', unsafe_allow_html=True)


# ===========================================================
#  PAGE 7 – VÉRIFIER LA CHAÎNE
# ===========================================================
elif "Vérifier la" in page:
    section("Audit d'intégrité", "Vérification complète de la chaîne")
    sep()

    chaine   = obtenir_chaine_complete()
    dossiers = obtenir_dossiers()
    c1, c2, c3 = st.columns(3)
    c1.metric("Blocs total",  len(chaine))
    c2.metric("Dossiers",     len(dossiers))
    c3.metric("Maillons",     len(chaine))

    st.markdown("")
    if st.button("→  Lancer l'audit complet", use_container_width=True):
        valide, message = verifier_chaine()
        badge(valide, "Chaîne intègre — aucune altération détectée" if valide else f"Chaîne compromise — {message}")
        sep()
        st.markdown('<div style="font-family:\'DM Mono\',monospace;font-size:.7rem;color:var(--text3);text-transform:uppercase;letter-spacing:.08em;margin-bottom:.7rem;">Détail par bloc</div>', unsafe_allow_html=True)
        for i, bloc in enumerate(chaine):
            if i == 0:
                st.markdown('<div style="font-family:\'DM Mono\',monospace;font-size:.78rem;color:var(--text2);padding:.25rem 0;">○ Bloc #0 (Genèse) — valide par définition</div>', unsafe_allow_html=True)
                continue
            h_recalc = calculer_hash(bloc["index"], bloc["horodatage"], bloc["donnees"], bloc["hash_precedent"])
            ok_h = h_recalc == bloc["hash"]
            ok_l = bloc["hash_precedent"] == chaine[i-1]["hash"]
            ok   = ok_h and ok_l
            col  = "var(--pulse)" if ok else "var(--danger)"
            ic   = "●" if ok else "✕"
            st.markdown(f'<div style="font-family:\'DM Mono\',monospace;font-size:.78rem;color:{col};padding:.22rem 0;">{ic} &nbsp; Bloc #{bloc["index"]} &nbsp;·&nbsp; {bloc["donnees"]["nom"]} &nbsp;·&nbsp; Hash {"ok" if ok_h else "invalide"} &nbsp;·&nbsp; Lien {"ok" if ok_l else "brisé"}</div>', unsafe_allow_html=True)


# ===========================================================
#  PAGE 8 – RÉINITIALISER
# ===========================================================
elif "Réinitialiser" in page:
    section("Réinitialiser", "Opération irréversible")
    sep()
    st.warning("Supprime tous les dossiers et repart avec uniquement le bloc genèse.")
    confirme = st.checkbox("Je confirme la suppression de toutes les données.")
    if confirme:
        if st.button("→  Réinitialiser maintenant", use_container_width=True):
            reinitialiser_chaine()
            st.success("Blockchain réinitialisée.")
            st.balloons()

# ----------------------------------------------------------
#  PIED DE PAGE
# ----------------------------------------------------------
sep()
st.markdown('<div class="mc-footer">MedChain · Projet pédagogique Python & Streamlit · Blockchain simulée</div>', unsafe_allow_html=True)
