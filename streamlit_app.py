"""Fredon : on dit une envie, on fait défiler des morceaux entiers."""
import streamlit as st
import streamlit.components.v1 as components

import interface
import musique

st.set_page_config(page_title="Fredon", page_icon="🎵", layout="wide", initial_sidebar_state="collapsed")

# L'interface occupe tout l'écran : on efface l'habillage de Streamlit.
st.markdown(
    """<style>
    header[data-testid="stHeader"],[data-testid="stToolbar"],[data-testid="stDecoration"],[data-testid="stStatusWidget"],footer{display:none!important}
    .stApp{background:#ff5a36}
    [data-testid="stMainBlockContainer"],.block-container{padding:0!important;max-width:none!important}
    [data-testid="stMain"]{overflow:hidden!important}
    [data-testid="stVerticalBlock"]{gap:0!important}
    .stElementContainer,[data-testid="stElementContainer"],[data-stale="true"]{opacity:1!important;transition:none!important}
    iframe[title*="fredon"]{position:fixed;inset:0;width:100vw!important;height:100vh!important;height:100dvh!important;border:0;z-index:10}
    </style>""",
    unsafe_allow_html=True,
)

fredon = components.declare_component("fredon", path=interface.dossier())


def secret(nom):
    try:
        valeur = str(st.secrets.get(nom, "")).strip()
    except Exception:  # aucun fichier de secrets
        return ""
    return "" if valeur.startswith("collez") else valeur


cles = musique.Cles(youtube=secret("YOUTUBE_API_KEY"), groq=secret("GROQ_API_KEY"))
etat = st.session_state

demande = fredon(
    reponse=etat.get("reponse"),
    config={"youtube": bool(cles.youtube), "ia": bool(cles.groq)},
    key="fredon",
    default=None,
)

if demande and demande.get("id") != etat.get("traitee"):
    etat.traitee = demande["id"]
    try:
        etat.fil, resultat = musique.repondre(demande, etat.get("fil"), cles)
    except musique.Souci as e:
        resultat = {"erreur": str(e)}
    etat.reponse = {"id": demande["id"], **resultat}
    st.rerun()
