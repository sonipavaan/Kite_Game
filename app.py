from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Kite City · Catch the Sky", page_icon="🪁", layout="wide")
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:wght@400;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');
.stApp { background:#f6f1e7; }
[data-testid="stHeader"], footer {display:none!important}
.block-container {max-width:1320px;padding:1.2rem 1.4rem 1rem}
.brand {display:flex;justify-content:space-between;align-items:center;padding:4px 3px 12px;color:#183a2d}
.brand b {font:700 15px 'Space Grotesk',sans-serif;letter-spacing:.12em;text-transform:uppercase}
.brand b i {font-style:normal;color:#ee704d;font-size:21px;margin-right:9px}
.brand span {font:11px 'DM Mono',monospace;letter-spacing:.12em;color:#68796d;text-transform:uppercase}
@media(max-width:700px){.block-container{padding:.6rem .45rem}.brand span{font-size:9px}}
</style>
<div class="brand"><b><i>✳</i>Kite City</b><span>Old Town · Festival Day · 3D adventure</span></div>
""", unsafe_allow_html=True)

game = Path(__file__).with_name("game.html").read_text(encoding="utf-8")
components.html(game, height=790, scrolling=False)
