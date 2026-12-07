import streamlit as st
import streamlit.components.v1 as components
import html
import base64
from pathlib import Path

st.set_page_config(page_title="A Message Written in the Stars ❤️", page_icon="💗", layout="centered")

YOUR_NAME = "Samuel Benedict"
RECIPIENT_NAME = "Rebecca"
PHOTO_PATH = Path(__file__).with_name("image.webp")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Great+Vibes&family=Playfair+Display:wght@500;600;700&display=swap');
[data-testid="stAppViewContainer"] {
 background:radial-gradient(circle at 12% 8%,rgba(255,190,210,.55),transparent 32%),
 radial-gradient(circle at 90% 20%,rgba(231,177,204,.45),transparent 30%),
 linear-gradient(145deg,#fff9f8,#fff0f4 58%,#f8e2ed);
 color:#512b3b;font-family:'DM Sans',sans-serif}
[data-testid="stHeader"],[data-testid="stToolbar"]{background:transparent}
.block-container{max-width:850px;padding-top:2.2rem;padding-bottom:4rem}
h1,h2,h3{font-family:'Playfair Display',serif!important;color:#743b55}
.hero{text-align:center;padding:2.4rem 1rem 1.2rem}
.kicker{font-size:.72rem;letter-spacing:4px;text-transform:uppercase;color:#b35d7c;font-weight:700}
.hero h1{font-size:clamp(2.6rem,7vw,4.8rem);line-height:1.08;margin:.8rem 0}
.hero p{max-width:640px;margin:auto;color:#896174;line-height:1.8;font-size:1.04rem}
.panel{background:rgba(255,255,255,.82);border:1px solid #f0ccda;border-radius:26px;
 padding:1.6rem;box-shadow:0 16px 48px rgba(115,54,82,.09);margin:1rem 0}
div.stButton>button{border:0;border-radius:999px;padding:.85rem 1.2rem;font-weight:700;
 background:linear-gradient(100deg,#d94e78,#a94370);color:white;min-height:3rem}
div.stButton>button:hover{color:white;transform:translateY(-2px)}
div[data-testid="stTextInput"] label{display:inline-block;background:#FFF5F8;border-radius:10px;padding:.45rem .75rem;color:#743b55;font-weight:700}
div[data-testid="stTextInput"] input{border-radius:15px;border:1px solid #e9bfd0;background:#FFFDFD;color:#512b3b;caret-color:#512b3b}
.signature{font-family:'Great Vibes',cursive;color:#a94370;font-size:2.1rem;text-align:right;margin-top:1rem}
.note{text-align:center;color:#a0788a;font-size:.85rem}
</style>
""", unsafe_allow_html=True)

components.html("""
<div id="floatLayer" style="position:fixed;inset:0;overflow:hidden;pointer-events:none;z-index:0"></div>
<style>@keyframes floatHeart{0%{transform:translateY(0) rotate(0);opacity:0}12%{opacity:.55}100%{transform:translateY(-110vh) rotate(35deg);opacity:0}}</style>
<script>
const layer=document.getElementById('floatLayer'),g=['♡','♥','💕','✧','💗'];
function add(){let e=document.createElement('span');e.textContent=g[Math.floor(Math.random()*g.length)];
e.style.cssText=`position:absolute;left:${Math.random()*100}%;bottom:-30px;color:#dc83a1;font-size:${14+Math.random()*22}px;animation:floatHeart ${8+Math.random()*8}s linear forwards`;
layer.appendChild(e);setTimeout(()=>e.remove(),17000)}
setInterval(add,650);
</script>
""", height=0)

st.markdown("""
<div class="hero">
 <div class="kicker">A little surprise, made with love</div>
 <h1>Samuel has a message for Rebecca… 💗</h1>
 <p>There is something I have been wanting to tell you.
 First, let me make this moment a little more special.</p>
</div>
<div class="panel" style="text-align:center">
 <div style="font-family:'Playfair Display',serif;font-size:1.4rem;color:#743b55">
 Every beautiful story deserves to be addressed to someone special. 💌
 </div>
 <p style="color:#987184;line-height:1.7;margin-bottom:0">Rebecca, open the surprise waiting for you.</p>
</div>
""", unsafe_allow_html=True)

if "revealed" not in st.session_state:
    st.session_state.revealed = False
if "reply" not in st.session_state:
    st.session_state.reply = None

if not st.session_state.revealed:
    if st.button("Open your surprise, Rebecca 💗", use_container_width=True):
        st.session_state.revealed = True
        st.session_state.reply = None
        st.rerun()

if st.session_state.revealed:
    her = html.escape(RECIPIENT_NAME)
    me = html.escape(YOUR_NAME)

    # Embed the uploaded portrait into the animated scene.
    if PHOTO_PATH.exists():
        photo_b64 = base64.b64encode(PHOTO_PATH.read_bytes()).decode("ascii")
        photo_src = f"data:image/webp;base64,{photo_b64}"
    else:
        photo_src = ""

    name_orbit = "".join([
        f"<span class='name name{i}'>I love you 💗</span>" for i in range(4)
    ])
    components.html(f"""
    <div class="stage">
      <div class="orbit orbit-a">{name_orbit}</div>
      <div class="orbit orbit-b"><span>💗 I love you 💗</span></div>
      <div class="portrait-wrap">
        <img class="portrait" src="{photo_src}" alt="Rebecca">
        <div class="portrait-glow"></div>
      </div>
      <div class="signature">{me}</div>
      <div class="spark p1">✦</div><div class="spark p2">✧</div>
      <div class="spark p3">♡</div><div class="spark p4">✦</div>
    </div>
    <style>
    .stage{{height:470px;max-width:720px;margin:14px auto 24px;position:relative;display:flex;
      align-items:center;justify-content:center;overflow:hidden;border-radius:28px;
      background:radial-gradient(circle,#fff 0,#fff3f7 48%,#f8e2ed 100%);border:1px solid #f0c9d8}}
    .portrait-wrap{{width:178px;height:178px;position:relative;z-index:4;border-radius:50%;padding:6px;
      background:linear-gradient(135deg,#f5b4c9,#b94c78,#f9d9e4);box-shadow:0 0 0 8px #ffffffa8,0 12px 40px #c36a8b55;
      animation:pictureMeet 1.8s cubic-bezier(.2,.8,.2,1) both}}
    .portrait{{width:100%;height:100%;object-fit:cover;object-position:center 25%;border-radius:50%;display:block}}
    .portrait-glow{{position:absolute;inset:-13px;border:1px solid #d986a5;border-radius:50%;animation:pulse 2s infinite}}
    .orbit{{position:absolute;border:1.5px solid rgba(211,102,143,.38);border-radius:50%;display:flex;align-items:center;justify-content:center}}
    .orbit-a{{width:340px;height:240px;animation:spin 15s linear infinite}}
    .orbit-b{{width:440px;height:330px;animation:spinReverse 21s linear infinite}}
    .name,.orbit-b span{{position:absolute;top:-14px;padding:6px 13px;border-radius:30px;background:#fff5f8;color:#ad4c73;
      font:600 14px 'DM Sans',sans-serif;white-space:nowrap;box-shadow:0 5px 18px #edc5d3}}
    .name0{{left:5%}}.name1{{right:5%;top:auto;bottom:-14px}}.name2{{left:-4%;top:45%}}.name3{{right:-4%;top:45%}}
    .orbit-b span{{top:auto;bottom:-14px}}
    .signature{{position:absolute;z-index:5;bottom:26px;font:34px 'Great Vibes',cursive;color:#963f65;text-shadow:0 3px 15px #e8b5c8}}
    .spark{{position:absolute;color:#d77b9a;font-size:25px;animation:twinkle 1.5s infinite alternate}}
    .p1{{top:12%;left:17%}}.p2{{top:18%;right:15%}}.p3{{bottom:18%;left:17%}}.p4{{bottom:18%;right:16%}}
    @keyframes spin{{to{{transform:rotate(360deg)}}}}@keyframes spinReverse{{to{{transform:rotate(-360deg)}}}}
    @keyframes pulse{{50%{{transform:scale(1.06);opacity:.5}}}}
    @keyframes pictureMeet{{0%{{transform:scale(.15) rotate(-18deg);opacity:0}}65%{{transform:scale(1.08) rotate(3deg);opacity:1}}100%{{transform:scale(1) rotate(0);opacity:1}}}}
    @keyframes twinkle{{to{{opacity:.3;transform:scale(1.5) rotate(30deg)}}}}
    @media(max-width:520px){{.stage{{height:390px}}.portrait-wrap{{width:145px;height:145px}}.orbit-a{{width:285px;height:200px}}.orbit-b{{width:350px;height:270px}}.name,.orbit-b span{{font-size:11px}}}}
    </style>
    """, height=490)

    st.markdown(f"""
    <div class="panel">
      <div style="text-align:center;color:#b45d7c;font-weight:700;letter-spacing:3px;font-size:.72rem">TO {her.upper()}, FROM MY HEART</div>
      <h2 style="text-align:center;font-size:2rem;margin-top:12px">Dear {her}, ❤️</h2>
      <p style="line-height:1.95;color:#70495b">I have tried to find the perfect words to explain what you mean to me, but some feelings are simply too beautiful to fit neatly into sentences. Still, I want to try.</p>
      <p style="line-height:1.95;color:#70495b">In a world filled with countless people, somehow our paths crossed. Out of all the places we could have been, all the people we could have met, life brought us into the same story. I cannot help but feel there was a little magic in that. Maybe we were written into the same chapter long before we knew it. Maybe that is what people mean when they say two souls can be <b>match made in heaven</b>.</p>
      <p style="line-height:1.95;color:#70495b">Your name has a way of making me smile, your presence makes ordinary moments feel special, and the thought of creating more memories with you gives me something genuinely lovely to look forward to.</p>
      <p style="line-height:1.95;color:#70495b">I do not promise to be perfect. But I can promise to be intentional: to listen, respect you, cheer you on, make you laugh, stand beside you, and never take the privilege of having you in my life for granted.</p>
      <p style="line-height:1.95;color:#70495b">I am asking for the chance to be your <b>best friend</b>, your <b>favourite person</b>, your teammate through life's little storms, and someone with whom you can be completely yourself. I want us to build something genuine, beautiful, and ours.</p>
      <div style="font-family:'Playfair Display',serif;text-align:center;color:#963f65;font-size:clamp(1.5rem,4vw,2.1rem);line-height:1.5;margin:28px 0">
        {her}, will you be my favourite person<br>and let me be yours? 💍
      </div>
      <p style="line-height:1.9;color:#70495b;text-align:center">Maybe the magic was never in the stars themselves. Maybe the magic was that they somehow led me to you. ❤️</p>
      <div class="signature">{me}</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### And now… what does your heart say? 💌")
    yes, time_col = st.columns(2)
    with yes:
        if st.button("YES, let's make our magic! 💖", use_container_width=True):
            st.session_state.reply = "yes"
            st.balloons()
    with time_col:
        if st.button("I need a little time 🌷", use_container_width=True):
            st.session_state.reply = "time"

    if st.session_state.reply == "yes":
        st.balloons()
        st.success("A new chapter begins! Here's to friendship, laughter and choosing each other. ❤️")
    elif st.session_state.reply == "time":
        st.info("Take all the time you need. Your feelings matter, and there is no pressure. 🌸")

st.markdown(f"<div class='note' style='padding-top:25px'>Made with love by {html.escape(YOUR_NAME)} · Some meetings feel like magic. ❤️</div>", unsafe_allow_html=True)
