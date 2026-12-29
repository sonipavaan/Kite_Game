import random

import streamlit as st

st.set_page_config(page_title="Kite City · The Great Run", page_icon="🪁", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');
:root { --ink:#172820; --paper:#f5f1e7; --green:#1e4637; --lime:#d2f36a; --orange:#fb7046; }
.stApp {background:var(--paper); color:var(--ink); font-family:'DM Sans',sans-serif;}
[data-testid="stHeader"] {background:transparent;} .block-container{max-width:1180px;padding-top:2.1rem;padding-bottom:3rem;}
h1,h2,h3 {font-family:'Space Grotesk',sans-serif!important;letter-spacing:-.045em;color:var(--ink)!important;}
.mast {display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #d8d2c5;padding:3px 0 18px;margin-bottom:28px;}
.brand {font:700 14px 'Space Grotesk';letter-spacing:.1em;text-transform:uppercase}.brand i{font-style:normal;color:#ef6542;font-size:22px;margin-right:8px}
.eyebrow {font:500 11px 'DM Mono';letter-spacing:.15em;text-transform:uppercase;color:#788078}
.hero {position:relative;background:#1e4637;color:white;border-radius:18px;padding:36px 38px;overflow:hidden;min-height:265px;}
.hero h1 {color:white!important;font-size:clamp(38px,5vw,64px);line-height:.98;margin:13px 0 15px;max-width:600px}
.hero p {color:#d3dfd5;font-size:16px;margin:0;max-width:520px;line-height:1.55}
.sun {position:absolute;width:180px;height:180px;border-radius:50%;background:#d2f36a;right:14%;top:40px;opacity:.96}
.kite {position:absolute;right:19%;top:73px;font-size:90px;transform:rotate(14deg);filter:drop-shadow(0 8px 5px #142d2477)}
.wind {position:absolute;right:7%;top:30px;color:#a7bcab;font:11px 'DM Mono';writing-mode:vertical-rl;letter-spacing:.25em}
.stat {background:#fffdf8;border:1px solid #e8e2d6;border-radius:13px;padding:17px 20px;min-height:94px}
.stat b {display:block;font:700 27px 'Space Grotesk';margin-top:7px}.stat span{font:10px 'DM Mono';text-transform:uppercase;letter-spacing:.1em;color:#85877f}
.panel {background:#fffdf8;border:1px solid #e8e2d6;border-radius:16px;padding:24px 25px;margin:10px 0}
.street {background:linear-gradient(180deg,#b7d8dc 0 45%,#ecbd72 45% 48%,#586961 48% 100%);border-radius:14px;min-height:170px;position:relative;overflow:hidden;padding:20px;color:#17362b}
.street:after {content:'🏢   🪟   🏬      🏙️     🏢   🪟   🏬';position:absolute;left:20px;bottom:27px;font-size:43px;letter-spacing:13px;white-space:nowrap}
.street:before {content:'🚲';position:absolute;left:47%;bottom:14px;font-size:32px;z-index:2}
.stButton>button {border-radius:9px;border:1px solid #1e4637;background:#1e4637;color:white;font-weight:700;padding:.62rem 1rem;transition:transform .15s,background .15s}
.stButton>button:hover {background:#2c614a;color:white;border-color:#2c614a;transform:translateY(-1px)}
div[data-testid="stRadio"] label {font-weight:600}.hint {color:#68756c;font-size:13px;line-height:1.5}
.badge {display:inline-block;border:1px solid #d2f36a;background:#edf7d6;border-radius:99px;padding:5px 10px;font:11px 'DM Mono';letter-spacing:.04em;color:#355433}
footer{visibility:hidden}
</style>
<div class="mast"><div class="brand"><i>✳</i>Kite City</div><div class="eyebrow">A neighborhood adventure · 01 / 01</div></div>
""", unsafe_allow_html=True)

if "stage" not in st.session_state:
    st.session_state.update(stage="intro", score=0, gust=0, rival=0, distance=5, stamina=3, rounds=0, log=[])

def reset():
    for key, value in dict(stage="intro", score=0, gust=0, rival=0, distance=5, stamina=3, rounds=0, log=[]).items():
        st.session_state[key] = value

def stats():
    a,b,c=st.columns(3)
    with a: st.markdown(f'<div class="stat"><span>Sky points</span><b>{st.session_state.score:02d}</b></div>',unsafe_allow_html=True)
    with b: st.markdown(f'<div class="stat"><span>Wind in the sail</span><b>{st.session_state.gust} <small style="font-size:14px">kt</small></b></div>',unsafe_allow_html=True)
    with c: st.markdown(f'<div class="stat"><span>Kite lead</span><b>{st.session_state.rival} <small style="font-size:14px">m</small></b></div>',unsafe_allow_html=True)

st.markdown('<section class="hero"><div class="sun"></div><div class="kite">🪁</div><div class="wind">WEST WIND · 8 KNOTS</div><div class="eyebrow" style="color:#c7d8cb">A ONE-SITTING CITY STORY</div><h1>Catch the wind.<br>Chase the sky.</h1><p>Win the rooftop kite match. Then race through the neighborhood to bring your runaway kite home.</p></section>',unsafe_allow_html=True)
st.write("")

if st.session_state.stage == "intro":
    left,right=st.columns([1.35,.65],gap="large")
    with left:
        st.markdown("### The rooftops are ready.")
        st.markdown('<p class="hint">It is festival afternoon in Old Town. Your bright little kite, <b>Sunbird</b>, is up against neighborhood favorite, Blue Comet. Read the wind, pick your line, and keep your string taut. There is a whole city waiting below.</p>',unsafe_allow_html=True)
        st.markdown("**How to play**  \\ 🪁 Pick a flying move each round. Smart choices earn points and build wind.  \\ 🏃 Once the kite breaks free, choose a route each block. Save your stamina for the finish.")
        if st.button("Take to the rooftops  →",use_container_width=True):
            st.session_state.stage="match"; st.rerun()
    with right:
        st.markdown('<div class="panel"><div class="eyebrow">TODAY’S FLIGHT PLAN</div><h3 style="margin:12px 0">01 — Kite match</h3><p class="hint">Read the gusts. Outsmart Blue Comet. Build your lead.</p><hr style="border-color:#eee8db"><h3 style="margin:12px 0">02 — City chase</h3><p class="hint">Pick your path through the market, tramline, and rooftops.</p><span class="badge">3–5 MIN · KEYBOARD-FREE</span></div>',unsafe_allow_html=True)
elif st.session_state.stage == "match":
    stats()
    st.markdown("### Kite match <span class='badge'>ROUND {}/4</span>".format(st.session_state.rounds+1),unsafe_allow_html=True)
    wind=random.Random(st.session_state.rounds+11).choice(["A steady west wind lifts the tails.","A cross-gust curls in from the river.","The air goes still. You’ll need a little patience.","A warm updraft rises between the rooftops."])
    st.markdown(f'<div class="panel"><div class="eyebrow">READ THE SKY</div><p style="font-size:19px;font-weight:600;margin:10px 0 4px">{wind}</p><div class="hint">Blue Comet is watching your line. Choose a move.</div></div>',unsafe_allow_html=True)
    col1,col2=st.columns([1.15,.85],gap="large")
    with col1:
        move=st.radio("Your flying move",["Climb — pull high into the wind","Sweep — cut across the gust","Feint — fake left, then dive","Reel — take in line and steady up"],label_visibility="collapsed")
        if st.button("Fly this round  ↗",use_container_width=True):
            outcomes={"Climb — pull high into the wind":(2,5),"Sweep — cut across the gust":(2,4),"Feint — fake left, then dive":(1,3),"Reel — take in line and steady up":(1,2)}
            points,gust=outcomes[move]; points += (st.session_state.rounds % 2)
            st.session_state.score+=points; st.session_state.gust+=gust
            st.session_state.rival=max(0,st.session_state.rival+random.choice([-1,0,1]))
            st.session_state.rounds+=1
            st.session_state.log.append(f"Round {st.session_state.rounds}: {move.split(' —')[0]} earned {points} sky points.")
            if st.session_state.rounds>=4: st.session_state.stage="breakaway"
            st.rerun()
    with col2:
        st.markdown('<div class="panel"><div class="eyebrow">YOUR RIVAL</div><div style="font-size:54px;margin:10px 0">🪁</div><b>Blue Comet</b><p class="hint">Fast on a crosswind. Loves a risky dive.</p><div class="eyebrow" style="margin-top:20px">MATCH TIP</div><p class="hint">No move is wrong; keep flying to build your lead and wind.</p></div>',unsafe_allow_html=True)
elif st.session_state.stage == "breakaway":
    st.markdown('<div class="panel" style="text-align:center;padding:36px"><div style="font-size:64px">🌬️ 🪁 💨</div><div class="eyebrow">OH NO · THE STRING SNAPS</div><h1 style="margin:12px">Sunbird is on the run!</h1><p class="hint" style="max-width:540px;margin:0 auto 20px">A festival gust catches your kite. It sails over the rooftops and toward the busy streets. The match is over—now it’s a race to bring Sunbird home.</p></div>',unsafe_allow_html=True)
    if st.button("Race after Sunbird  →",use_container_width=True): st.session_state.stage="chase"; st.rerun()
elif st.session_state.stage in ("chase","finish"):
    if st.session_state.stage=="chase":
        stats()
        st.markdown(f"### City chase <span class='badge'>BLOCK {6-st.session_state.distance} / 5</span>",unsafe_allow_html=True)
        st.markdown('<div class="street"><span class="eyebrow">OLD TOWN · FESTIVAL ROUTE</span></div>',unsafe_allow_html=True)
        st.markdown(f'<div class="panel"><div class="eyebrow">SUNBIRD IS {st.session_state.distance} BLOCKS AHEAD</div><p style="font-size:19px;font-weight:600;margin:8px 0">The market is buzzing. A tram bell rings up ahead.</p><div class="hint">Stamina: {"● "*st.session_state.stamina}{"○ "*(3-st.session_state.stamina)} · The kite is drifting toward the clock tower.</div></div>',unsafe_allow_html=True)
        route=st.radio("Choose your route",["Market dash — weave through the festival stalls","Tramline — follow the clear tracks","Rooftop shortcut — climb the fire escape"],horizontal=False)
        if st.button("Make your move  →",use_container_width=True):
            if "Market" in route: delta=2; msg="You dart between the flower stalls and gain ground!"
            elif "Tramline" in route: delta=1; msg="A tram slows you down, but the clear path keeps you moving."
            else:
                if st.session_state.stamina>0: delta=3; st.session_state.stamina-=1; msg="A nimble rooftop hop cuts a whole block off the chase!"
                else: delta=0; msg="Your legs are cooked. The fire escape takes too long."
            st.session_state.distance=max(0,st.session_state.distance-delta)
            if st.session_state.distance==0: st.session_state.stage="finish"
            elif st.session_state.rounds>0 and random.random()<.26:
                st.session_state.stamina=min(3,st.session_state.stamina+1); msg+=" A friendly vendor hands you a lemonade! +1 stamina."
            st.session_state.log.append(msg); st.rerun()
        with st.expander("Flight journal"):
            for item in st.session_state.log: st.write("· "+item)
    else:
        st.markdown('<div class="panel" style="text-align:center;padding:40px"><div style="font-size:65px">🏁 🪁 🎉</div><div class="eyebrow">HOME SAFE · FESTIVAL STILL GOING</div><h1 style="margin:12px">You caught the sky.</h1><p class="hint">Sunbird lands right in your hands as the whole block cheers. Blue Comet gives you a nod. The rooftops will remember this one.</p></div>',unsafe_allow_html=True)
        stats()
        with st.expander("Your flight journal"):
            for item in st.session_state.log: st.write("· "+item)
    if st.button("Play again  ↻"): reset(); st.rerun()

st.markdown('<div style="text-align:center;padding-top:24px" class="eyebrow">MADE FOR WINDY DAYS AND LONG WAY HOMES</div>',unsafe_allow_html=True)
