"""Streamlit version of the website «Inclusive English Classroom».

The website itself is the static page index.html (the same file is published
on GitHub Pages). This app shows that page inside Streamlit.
"""
import base64
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).parent
PAGES_URL = "https://ramzan02ur-glitch.github.io/inclusive-english-classroom/"

st.set_page_config(page_title="Inclusive English Classroom", layout="wide")

# Hide Streamlit's default top padding so the website fills the window.
st.markdown(
    "<style>[data-testid='stMainBlockContainer'],.block-container{max-width:100%;padding:3.5rem 1.5rem 0}</style>",
    unsafe_allow_html=True,
)


@st.cache_data
def load_page() -> str:
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    photo = ROOT / "campus.jpg"
    if photo.exists():
        data = base64.b64encode(photo.read_bytes()).decode()
        html = html.replace('src="campus.jpg"', f'src="data:image/jpeg;base64,{data}"')
    return html


with st.sidebar:
    st.header("Inclusive English Classroom")
    st.write(
        "A practical website for future English teachers in higher education. "
        "Product of the group project «Inclusive education in higher education: "
        "experience, challenges, and prospects», Kazakh Ablai Khan University, 2026."
    )
    st.link_button("Open the website on GitHub Pages", PAGES_URL)
    st.caption("Bakhitzhan R.B., Dolgov R.V., Pernebek M.A., Toltebay K.Zh., Heraskova V.D.")

# st.iframe replaces the older components.html in recent Streamlit versions.
if hasattr(st, "iframe"):
    st.iframe(load_page(), height=900)
else:
    import streamlit.components.v1 as components

    components.html(load_page(), height=900, scrolling=True)
