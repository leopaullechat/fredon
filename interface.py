"""L'interface de Fredon (page, style, affiches, comportement), écrite dans un dossier temporaire au démarrage."""
import hashlib
import tempfile
from pathlib import Path

FICHIERS = {}

FICHIERS['index.html'] = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Fredon</title>
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<!-- YouTube refuse la lecture si la page ne dit pas d'où elle vient (erreur 153) -->
<meta name="referrer" content="strict-origin-when-cross-origin">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gabarito:wght@400;500;700;900&display=swap">
<link rel="stylesheet" href="style.css">
</head>
<body>
<main id="home">
  <header><span class="logo">Fredon</span><button class="lib" type="button" data-lib><span>My songs</span></button></header>
  <button id="mic" type="button" aria-describedby="say">
    <svg viewBox="0 0 400 400" aria-hidden="true">
      <circle class="r r1" cx="200" cy="200" r="196" fill="#ff7c55"/>
      <circle class="r r2" cx="200" cy="200" r="152" fill="#ffc9dc"/>
      <g class="body"><g transform="rotate(24 200 200)">
        <path d="M172 190h56l-11 176a17 17 0 0 1-34 0z" fill="#220a1c"/>
        <path d="M206 190h22l-11 176a17 17 0 0 1-15 17z" fill="#4d1c42"/>
        <rect x="188" y="222" width="24" height="42" rx="12" fill="#ff5a36"/>
        <rect x="193" y="228" width="14" height="16" rx="7" fill="#fff6f1"/>
        <circle cx="200" cy="112" r="70" fill="#fff6f1"/>
        <clipPath id="hd"><circle cx="200" cy="112" r="70"/></clipPath>
        <g clip-path="url(#hd)"><circle cx="236" cy="130" r="74" fill="#f3b9c4"/><circle cx="184" cy="100" r="66" fill="#fff6f1"/>
        <path stroke="#220a1c" stroke-width="3.5" fill="none" d="M130 62q70 26 140 0M124 88q76 30 152 0M124 136q76-30 152 0M130 162q70-26 140 0M152 40q-26 72 0 144M176 40q-12 72 0 144M200 40v144M224 40q12 72 0 144M248 40q26 72 0 144"/></g>
        <rect x="124" y="100" width="152" height="24" rx="12" fill="#220a1c"/><rect x="132" y="105" width="66" height="6" rx="3" fill="#7d4a70"/>
        <path d="M162 172h76l-6 24h-64z" fill="#ff5a36"/>
      </g></g>
    </svg><b id="micl">Say it</b>
  </button>
  <form class="ask" id="ask">
    <h1>What do you feel like hearing?</h1>
    <div class="box">
      <label class="sr" for="q">Music style or mood</label>
      <textarea id="q" maxlength="240" placeholder="A style, a mood, a moment…" enterkeyhint="go"></textarea>
      <div><span id="say" role="status">Type, or tap the mic.</span><button class="go">Play</button></div>
    </div>
    <div class="ideas" id="ideas"></div>
  </form>
  <p id="src"></p>
</main>

<section id="feed" hidden aria-label="For you">
  <div id="top">
    <button type="button" id="back" aria-label="Back to home"></button>
    <form id="re"><label class="sr" for="q2">Edit your request</label><input id="q2" maxlength="240" enterkeyhint="go"><button aria-label="Restart the feed"></button></form>
    <span style="display:flex;gap:8px;flex:none"><button type="button" id="mute" aria-label="Mute"></button><button type="button" id="libb" data-lib aria-label="My songs"></button></span>
  </div>
  <div id="scroll" tabindex="0" aria-label="Song feed"><div id="list"></div><div id="yt" hidden><div id="ytin"></div></div></div>
  <button type="button" id="son" hidden>Tap for sound</button>
  <form id="adj"><div id="adjc"></div><label class="sr" for="qa">Add a detail to this feed</label><input id="qa" maxlength="120" autocomplete="off" enterkeyhint="go" placeholder="Make it… more guitar, in French"><button type="button" id="adjm" aria-label="Say a detail"></button><button aria-label="Apply this detail"></button></form>
  <div class="saut"><button type="button" id="prec" aria-label="Previous song"></button><button type="button" id="suiv" aria-label="Next song"></button></div>
</section>
<dialog id="lib" aria-labelledby="lh"><header><h2 id="lh">My songs</h2><button type="button" id="libx" aria-label="Close"></button></header><div id="libc"></div></dialog>
<div id="toast" role="status"></div>
<script src="affiches.js"></script>
<script src="app.js"></script>
</body>
</html>
'''

FICHIERS['style.css'] = r''':root{--red:#ff5a36;--ink:#220a1c;--pink:#ffc9dc;--paper:#fff6f1;--pt:env(safe-area-inset-top,0px);--pb:env(safe-area-inset-bottom,0px)}
*{box-sizing:border-box;min-width:0}
html,body{height:100%}
body{margin:0;background:var(--red);color:var(--ink);color-scheme:light;font:16px/1.45 Gabarito,"Trebuchet MS",system-ui,sans-serif;overflow:hidden}
button,input,textarea{font:inherit;color:inherit}
button{cursor:pointer;border:0;background:none;padding:0;touch-action:manipulation}
:focus-visible{outline:3px solid var(--ink);outline-offset:3px}
[hidden]{display:none!important}
svg.i{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round;display:block}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
#home{height:100%;overflow:auto;display:grid;grid-template:auto 1fr auto/minmax(0,.8fr) minmax(0,1fr);column-gap:4vw;padding:calc(18px + var(--pt)) max(5vw,18px) calc(18px + var(--pb));max-width:1320px;margin:auto}
#home header{grid-column:1/-1;display:flex;justify-content:space-between;align-items:center}
.logo{font-weight:900;font-size:26px;letter-spacing:-.02em}
.lib{display:flex;gap:8px;align-items:center;height:44px;padding:0 16px;border-radius:22px;background:var(--ink);color:var(--paper);font-weight:500}
.ask{align-self:center;padding-block:20px}
.ask h1{font-size:clamp(36px,5.4vw,66px);line-height:1;letter-spacing:-.03em;font-weight:900;margin:0 0 24px;text-wrap:balance}
.box{background:var(--paper);border-radius:26px;padding:16px 16px 14px 20px;display:grid;gap:8px}
.box:focus-within{outline:3px solid var(--ink)}
.box textarea{border:0;background:none;resize:none;outline:0;font-size:19px;line-height:1.35;width:100%;height:78px}
.box textarea::placeholder{color:#7b5b68;opacity:1}
.box div{display:flex;justify-content:space-between;align-items:center;gap:12px}
#say{font-size:14px;color:#6a4757}
.go{background:var(--ink);color:var(--paper);height:48px;padding:0 24px;border-radius:24px;font-weight:700;flex:none}
.go:hover{background:#44183a}
.ideas{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px}
.ideas button{background:var(--pink);min-height:44px;padding:8px 16px;border-radius:22px;font-weight:500;text-align:left}
.ideas button:hover{background:var(--paper)}
#mic{align-self:center;justify-self:center;width:min(100%,62vh,470px);position:relative;border-radius:50%}
#mic svg{width:100%;display:block;overflow:visible}
#mic .r{transform-origin:200px 200px;transition:transform .12s linear}
#mic.on .r1{animation:pu 1.1s ease-in-out infinite alternate}
#mic.on .r2{animation:pu 1.1s .25s ease-in-out infinite alternate}
#mic.on .body{animation:sh .5s ease-in-out infinite alternate}
#mic .body{transform-origin:200px 260px}
#mic b{position:absolute;left:50%;bottom:4%;translate:-50% 0;background:var(--ink);color:var(--paper);border-radius:22px;padding:10px 20px;white-space:nowrap;font-weight:700}
@keyframes pu{to{transform:scale(1.09)}}
@keyframes sh{from{transform:rotate(-2deg)}to{transform:rotate(3deg)}}
#src{grid-column:1/-1;font-size:14px;margin:0;max-width:76ch}
@media(max-width:760px){
 #home{grid-template:auto auto auto 1fr/minmax(0,1fr)}
 #mic{width:min(64vw,34vh,280px);margin-top:6px}
 #mic b{font-size:15px;padding:8px 16px}
 .ask{order:2;padding-block:14px;align-self:start}#src{order:3;align-self:end}
 .ask h1{font-size:clamp(34px,10vw,46px);margin-bottom:16px}
}
#feed{position:fixed;inset:0;background:var(--ink)}
#scroll{height:100%;overflow-y:auto;scroll-snap-type:y mandatory;overscroll-behavior:contain;scrollbar-width:none;outline-offset:-4px}
#scroll::-webkit-scrollbar{display:none}
.card{height:100%;position:relative;scroll-snap-align:start;scroll-snap-stop:always;overflow:hidden;background:var(--c0);color:var(--c3);user-select:none;-webkit-user-select:none}
.card canvas{position:absolute;inset:0;width:100%;height:100%}
.card .tap{position:absolute;inset:0;width:100%;height:100%;outline-offset:-8px}
.cover{position:absolute;left:50%;top:38%;translate:-50% -50%;width:min(62vw,40vh,440px);aspect-ratio:1;object-fit:cover;border-radius:14px;box-shadow:0 18px 0 -6px color-mix(in srgb,var(--c3) 22%,transparent);pointer-events:none}
.info{position:absolute;left:max(5vw,18px);right:96px;bottom:calc(108px + var(--pb));max-width:620px;pointer-events:none}
.info h2{font-size:clamp(30px,5.4vw,54px);line-height:1.02;letter-spacing:-.025em;font-weight:900;margin:0 0 6px;text-wrap:balance;overflow-wrap:break-word;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden;padding-bottom:.08em}
.info p{margin:0;font-size:17px}.info .by{font-weight:700}
.info .why{font-size:15px;margin-top:8px}
.info a{pointer-events:auto;display:inline-flex;align-items:center;min-height:44px;margin-top:10px;padding:0 18px;border-radius:22px;background:var(--c3);color:var(--c0);font-weight:700;text-decoration:none;white-space:nowrap}
.rail{position:absolute;right:max(1.6vw,10px);bottom:calc(108px + var(--pb));display:grid;gap:10px;justify-items:center}
.rail button{display:grid;justify-items:center;gap:3px;font-size:13px;font-weight:500;width:72px;line-height:1.1}
.rail span{width:50px;height:50px;border-radius:50%;display:grid;place-items:center;background:var(--c3);color:var(--c0);box-shadow:0 0 0 4px var(--c0);transition:scale .15s}
.rail b{font-weight:500;background:var(--c0);border-radius:8px;padding:2px 5px}
.rail button:active span{scale:.88}
.rail [aria-pressed=true] span{background:var(--red);color:#fff}
.rail [aria-pressed=true] svg{fill:currentColor}
.card :focus-visible{outline-color:var(--c3)}
.bar{position:absolute;z-index:2;left:0;right:0;bottom:0;height:calc(34px + var(--pb));cursor:pointer;touch-action:none}
.bar::before,.bar i{content:'';position:absolute;left:16px;right:16px;bottom:calc(12px + var(--pb));height:6px;border-radius:3px;background:var(--c3)}
.bar::before{opacity:.24}.bar i{transform-origin:0 0;transform:scaleX(0)}
.bar u{position:absolute;bottom:calc(15px + var(--pb));width:16px;height:16px;margin:0 0 -8px -8px;border-radius:50%;background:var(--c3);transition:scale .12s}
.bar em{position:absolute;bottom:calc(36px + var(--pb));translate:-50% 0;padding:6px 14px;border-radius:16px;background:var(--ink);color:var(--paper);font-style:normal;font-weight:700;white-space:nowrap;opacity:0;pointer-events:none}
.bar.on u{scale:1.6}.bar.on em{opacity:1}
.card .bar:focus-visible{outline-offset:-3px;border-radius:12px}
.pp{position:absolute;left:50%;top:40%;translate:-50% -50%;width:96px;height:96px;border-radius:50%;background:var(--ink);color:var(--paper);display:grid;place-items:center;pointer-events:none}
.pp svg{width:44px;height:44px;fill:currentColor}
.card:not(.paused) .pp{display:none}
.burst{position:absolute;width:120px;height:120px;translate:-50% -50%;color:var(--red);pointer-events:none;animation:bu .8s ease-out forwards}
.burst svg{width:100%;height:100%;fill:currentColor;stroke:#fff;stroke-width:1.2}
@keyframes bu{0%{scale:.3;rotate:-14deg}35%{scale:1.15;rotate:6deg}60%{scale:1;opacity:1}100%{scale:1.3;opacity:0}}
#top{position:absolute;z-index:3;top:calc(12px + var(--pt));left:max(1.6vw,10px);right:max(1.6vw,10px);display:flex;gap:8px;justify-content:space-between}
#top button{width:46px;height:46px;border-radius:50%;background:var(--ink);color:var(--paper);display:grid;place-items:center;flex:none;position:relative}
#re{flex:1 1 0;max-width:480px;display:flex;background:var(--ink);color:var(--paper);border-radius:23px;height:46px;padding-left:18px}
#re:focus-within{outline:3px solid var(--paper)}
#re input{flex:1;border:0;background:none;outline:0;font-size:16px;font-weight:500;width:100%;text-overflow:ellipsis}
#top :focus-visible{outline-color:var(--paper)}#re input:focus-visible{outline:0}
#toast{position:fixed;z-index:9;left:50%;top:calc(72px + var(--pt));translate:-50% 0;background:var(--paper);color:var(--ink);padding:10px 18px;border-radius:20px;font-weight:500;max-width:min(88vw,460px);width:max-content;text-align:center;opacity:0;transition:opacity .2s;pointer-events:none}
#toast.on{opacity:1}
.wait{position:absolute;inset:0;display:grid;place-items:center;color:var(--paper);font-size:22px;font-weight:700;padding:20px;text-align:center}
dialog{border:0;padding:0;background:var(--paper);color:var(--ink);border-radius:26px;width:min(92vw,520px);max-height:82vh;overflow:auto}
dialog::backdrop{background:#220a1cb8}
dialog header{display:flex;justify-content:space-between;align-items:center;padding:18px 12px 6px 22px;position:sticky;top:0;background:var(--paper)}
dialog h2{margin:0;font-size:28px;font-weight:900}
dialog header button{width:44px;height:44px;display:grid;place-items:center}
dialog ul{list-style:none;margin:0;padding:4px 12px 16px 22px}
dialog li{display:flex;align-items:center;gap:8px;border-top:1px solid #f0d5d5}
dialog li>button:first-child{flex:1;display:flex;gap:14px;align-items:center;text-align:left;padding:10px 0;min-height:64px}
dialog li i{width:46px;height:46px;border-radius:10px;flex:none;background-size:cover}
dialog li small{display:block;font-size:14px;color:#6a4757}
dialog li>button:last-child{width:44px;height:44px;display:grid;place-items:center}
dialog p{padding:0 22px 22px;margin:0}
@media(max-height:560px){.rail{gap:4px}.rail span{width:40px;height:40px}.rail button{font-size:0}}

/* champ « préciser » */
#adj{position:absolute;z-index:3;left:12px;right:12px;bottom:calc(44px + var(--pb));max-width:520px;margin:auto;height:50px;display:flex;align-items:center;background:var(--ink);color:var(--paper);border-radius:25px;padding:0 4px 0 18px;transition:opacity .15s}
#adj input{flex:1;height:100%;border:0;background:none;outline:0;font-size:16px;font-weight:500;width:100%;text-overflow:ellipsis}#adj input::placeholder{color:#d9bfcb;opacity:1}
#adj>button{width:44px;height:44px;border-radius:50%;display:grid;place-items:center;flex:none}
#adj:focus-within{outline:3px solid var(--paper)}#adj :focus-visible{outline-color:var(--paper)}#adj input:focus-visible{outline:0}
#adj.on{background:var(--red);color:#fff}#adj.on input::placeholder{color:#fff}
#adjc{position:absolute;left:0;right:0;bottom:60px;display:none;gap:8px;flex-wrap:wrap}#adj:focus-within #adjc{display:flex}
#adjc button{min-height:44px;padding:8px 16px;border-radius:22px;background:var(--pink);color:var(--ink);font-weight:500}
#feed.seek #adj{opacity:0}
#son{position:absolute;z-index:4;left:50%;top:calc(72px + var(--pt));translate:-50% 0;min-height:48px;padding:0 24px;border-radius:24px;background:var(--paper);color:var(--ink);font-weight:700;white-space:nowrap}
@media(max-height:720px){.rail{gap:6px}.rail span{width:44px;height:44px}.rail b{display:none}}
/* lecteur YouTube : un seul, posé sur la carte active, jamais recouvert */
#scroll{position:relative}#list{height:100%}
.video,#yt{position:absolute;left:50%;transform:translateX(-50%);width:min(94vw,66vh,820px);aspect-ratio:16/9;border-radius:14px;overflow:hidden;background:#000}
.video{top:var(--vt);object-fit:cover;pointer-events:none}
#yt{z-index:2}#yt iframe{width:100%;height:100%;border:0;display:block}
.card.yt .pp{top:auto;bottom:34%}
.info .why{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.saut{position:absolute;z-index:3;left:max(1.6vw,10px);top:50%;translate:0 -50%;display:none;gap:10px}
.saut button{width:46px;height:46px;border-radius:50%;background:var(--ink);color:var(--paper);display:grid;place-items:center}
.saut button:first-child svg{rotate:-90deg}.saut button:last-child svg{rotate:90deg}
@media(hover:hover) and (min-width:900px){.saut{display:grid}}
.info h2{font-size:clamp(26px,4.4vw,46px)}
'''

FICHIERS['affiches.js'] = r''''use strict';
/* Affiches animées derrière les morceaux. m : dessin, c : [fond, forme, accent, texte].
   Les noms de thèmes doivent rester les mêmes que THEMES dans musique.py. */
const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const THEMES={
  noel: {m:'neige', c:['#b3202c','#0f5a3c','#ffe3b0','#fff7ea']},
  lofi: {m:'vinyl', c:['#f6b58c','#5b3a6e','#fff0dc','#2b1536']},
  ambient: {m:'orbs', c:['#1d3f72','#5f9fd6','#ffd9c2','#f4f8ff']},
  piano: {m:'waves', c:['#d9dfe8','#29406b','#e2583e','#14203a']},
  classique: {m:'rays', c:['#f2d38b','#9c2a2a','#fff7e2','#3a0f12']},
  jazz: {m:'tiles', c:['#1f4e8c','#f0a63a','#f7ede0','#fdf6ea']},
  bossa: {m:'waves', c:['#ffd45e','#0f8a7b','#ff6f4e','#123a36']},
  folk: {m:'waves', c:['#e9c9a1','#6a4a2b','#c9502c','#33200f']},
  chanson: {m:'vinyl', c:['#f3a6b5','#7a1330','#fff1ea','#42081a']},
  soul: {m:'orbs', c:['#8a2140','#f08a5d','#ffd9b8','#fff2e6']},
  funk: {m:'tiles', c:['#ff8a1f','#7a1fa0','#ffe9a8','#360c48']},
  house: {m:'bars', c:['#ff4f8b','#2b1a6b','#ffe45c','#1d0b3d']},
  techno: {m:'bars', c:['#16161a','#e9ff3d','#f2f2ee','#f7f7f2']},
  dnb: {m:'rays', c:['#0b6e6e','#ff7a3d','#d8fff2','#effffa']},
  rap: {m:'tiles', c:['#2c2350','#ff5a36','#f6d8ff','#fbf2ff']},
  rock: {m:'rays', c:['#e23222','#1b0d10','#ffd8a0','#fff3e6']},
  metal: {m:'rays', c:['#1a1a1d','#c4161c','#d6d6d2','#f3f1ec']},
  pop: {m:'orbs', c:['#ffd0e4','#2f6bff','#ff4d4d','#1a1f4a']},
  synth: {m:'sun', c:['#241352','#ff4fa0','#ffc24a','#fdeaff']},
  reggae: {m:'sun', c:['#f7c531','#1f7a3d','#d8332a','#2a2408']},
  afro: {m:'tiles', c:['#e85d1f','#14532d','#ffe08a','#2b1204']},
  latin: {m:'sun', c:['#ff6b5a','#5a1140','#ffd84d','#3a0726']},
};
const DR={
neige(g,w,h,cx,cy,R,t,L,c,r){g.fillStyle=c[1];for(let k=0;k<3;k++){const n=5+k*2,H=R*(1.25-k*.25);g.globalAlpha=[.45,.7,1][k];for(let i=0;i<=n;i++){const x=(i+(k%2?.5:0))*w/n,b=cy+R*(.95+k*.12);for(let j=0;j<3;j++){const y=b-H*(j*.27),s=H*(.36-j*.085);g.beginPath();g.moveTo(x-s,y);g.lineTo(x,y-H*.46);g.lineTo(x+s,y);g.fill()}}}g.globalAlpha=1;
  g.fillStyle=c[2];ci(g,cx+R*.8,cy-R*.95,R*(.26+L*.06));const q=rng(r+3);g.fillStyle=c[3];for(let i=0;i<80;i++){const x=q()*w,v=.03+q()*.06,y=((q()+t*v)%1)*(cy+R*1.2);ci(g,x+Math.sin(t+i)*8,y,1.5+q()*4)}},
vinyl(g,w,h,cx,cy,R,t,L,c){g.fillStyle=c[1];ci(g,cx,cy,R*1.06);g.strokeStyle=c[0];g.globalAlpha=.35;g.lineWidth=1.5;for(let i=0;i<13;i++){g.beginPath();g.arc(cx,cy,R*(.46+i*.045)+Math.sin(t*2+i)*L*3,0,7);g.stroke()}
  g.globalAlpha=.2;g.fillStyle=c[2];for(const a of[0,Math.PI]){g.beginPath();g.moveTo(cx,cy);g.arc(cx,cy,R*1.04,a-.95,a-.6);g.fill()}g.globalAlpha=1;
  g.save();g.translate(cx,cy);g.rotate(t*1.4);g.fillStyle=c[2];ci(g,0,0,R*.38);g.fillStyle=c[0];g.beginPath();g.arc(0,0,R*.38,0,Math.PI);g.fill();g.fillStyle=c[1];ci(g,0,0,R*.05);g.restore();
  g.strokeStyle=c[3];g.lineCap='round';g.lineWidth=R*.05;g.beginPath();g.moveTo(cx+R*1.12,cy-R*.95);g.lineTo(cx+R*1.02,cy+R*.15);g.lineTo(cx+R*(.72-L*.02),cy+R*.5);g.stroke();g.fillStyle=c[3];ci(g,cx+R*1.12,cy-R*.95,R*.11)},
waves(g,w,h,cx,cy,R,t,L,c){g.fillStyle=c[2];ci(g,cx+R*.25,cy-R*.35,R*(.52+L*.1));for(let k=0;k<4;k++){g.globalAlpha=[.35,.55,.8,1][k];g.fillStyle=k==3?c[0]:c[1];g.beginPath();g.moveTo(0,h);for(let x=0;x<=w+12;x+=12)g.lineTo(x,cy+R*(-.1+k*.36)+Math.sin(x/R*(1.5+k*.3)+t*(.5+k*.22)+k*2)*R*(.09+L*.2));g.lineTo(w+12,h);g.fill()}g.globalAlpha=1},
bars(g,w,h,cx,cy,R,t,L,c,r,f){const n=Math.max(9,Math.round(w/64)),bw=w/n;for(let i=0;i<n;i++){const v=f?f[2+Math.floor(Math.abs(i-(n-1)/2)*2.2)]/255:.35+.3*Math.sin(t*3+i*1.7)*L*2,H=R*(.14+v*1.15);g.fillStyle=i%4==1?c[2]:c[1];g.beginPath();g.roundRect(i*bw+bw*.12,cy-H,bw*.76,H*2,bw*.38);g.fill()}},
orbs(g,w,h,cx,cy,R,t,L,c){const z=[[.0,0,.92,1],[.75,-.45,.5,2],[-.7,.42,.42,2],[.55,.62,.26,1],[-.85,-.6,.24,1]];z.forEach(([x,y,s,k],i)=>{g.fillStyle=c[k];g.globalAlpha=i?1:.95;ci(g,cx+R*(x+Math.sin(t*.5+i*2)*.07),cy+R*(y+Math.cos(t*.4+i)*.08),R*s*(1+L*(i?.35:.14)))});g.globalAlpha=1;g.fillStyle=c[0];ci(g,cx-R*.18,cy+R*.02,R*(.36+L*.1));},
tiles(g,w,h,cx,cy,R,t,L,c,r,f,b){const s=R*.44,n=Math.ceil(w/s/2)+1,m=2,bt=Math.floor(b),fr=clamp((b-bt)*2.5);for(let i=-n;i<=n;i++)for(let j=-m;j<=m;j++){const k=Math.abs(i*7+j*13+r)%4,turn=Math.abs(i*3+j*5+bt)%6==0?fr:0,x=cx+i*s,y=cy+j*s;if((i*5+j*3+r)%7==0)continue;g.save();g.translate(x,y);g.rotate((k+Math.floor((bt+i*3+j*5)/6)+turn)*Math.PI/2);g.fillStyle=(i+j*2+r)%3==0?c[2]:c[1];g.beginPath();g.moveTo(-s/2,-s/2);g.arc(-s/2,-s/2,s*.96,0,Math.PI/2);g.fill();g.restore()}},
rays(g,w,h,cx,cy,R,t,L,c){const n=22;for(const[q,k,sp]of[[1.5+L*.6,1,.05],[.86+L*.7,2,-.09]]){g.fillStyle=c[k];g.beginPath();for(let i=0;i<n*2;i++){const a=i/n*Math.PI+t*sp,rr=R*q*(i%2?.5:1-.22*(i%6==0));g.lineTo(cx+Math.cos(a)*rr,cy+Math.sin(a)*rr)}g.fill()}g.fillStyle=c[0];ci(g,cx,cy,R*(.24+L*.12))},
sun(g,w,h,cx,cy,R,t,L,c){g.fillStyle=c[2];ci(g,cx,cy,R*(1+L*.05));g.fillStyle=c[0];for(let i=0;i<7;i++){const p=((i+t*.35)%7)/7;g.fillRect(cx-R*1.2,cy+R*(.0+p*1.05),R*2.4,R*(.015+p*.11))}g.fillStyle=c[1];g.beginPath();g.moveTo(0,cy+R*1.2);const n=8;for(let i=0;i<=n;i++){const x=i*w/n;g.lineTo(x,cy+R*(i%2?.62+L*.1-(i%4==1?.2:0):1.02))}g.lineTo(w,cy+R*1.2);g.fill()},
rain(g,w,h,cx,cy,R,t,L,c,r){DR.waves(g,w,h,cx,cy+R*.2,R,t,L,c);g.strokeStyle=c[3];g.globalAlpha=.5;g.lineCap='round';g.lineWidth=3;const q=rng(r+5);for(let i=0;i<70;i++){const x=q()*w*1.1,y=((q()+t*(.5+q()*.4))%1)*(cy+R*1.1),l=14+q()*26;g.beginPath();g.moveTo(x,y);g.lineTo(x-l*.22,y+l);g.stroke()}g.globalAlpha=1}
};
const ci=(g,x,y,r)=>{g.beginPath();g.arc(x,y,Math.max(0,r),0,7);g.fill()};

function peindre(carte,t,niveau){const cv=carte.cv;if(!cv)return;const w=cv.clientWidth,h=cv.clientHeight,d=Math.min(devicePixelRatio||1,2);if(!w)return;
  if(cv.width!=Math.round(w*d)||cv.height!=Math.round(h*d)){cv.width=Math.round(w*d);cv.height=Math.round(h*d)}
  const g=cv.getContext('2d'),{m,c}=carte.theme;g.setTransform(d,0,0,d,0,0);g.fillStyle=c[0];g.fillRect(0,0,w,h);
  carte.lv=(carte.lv??.2)+(niveau-(carte.lv??.2))*.2;const large=w>h*1.1;
  DR[m](g,w,h,w*.5,h*.4,Math.min(w*(large?.3:.46),h*.3),t,carte.lv,c,carte.graine,null,t*1.8);
  const y=h*.7,f=g.createLinearGradient(0,y-h*.07,0,y);f.addColorStop(0,c[0]+'00');f.addColorStop(1,c[0]);g.fillStyle=f;g.fillRect(0,y-h*.07,w,h)}
'''

FICHIERS['app.js'] = r''''use strict';
{
const $=i=>document.getElementById(i);
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const https=u=>String(u||'').startsWith('https://')?String(u):'';
const P={heart:'M12 20.5S3.5 15.6 3.5 9.4A4.6 4.6 0 0 1 12 7a4.6 4.6 0 0 1 8.5 2.4c0 6.2-8.5 11.1-8.5 11.1z',down:'M4 8c3 0 3 8 6.5 8S14 11 20 11',up:'M3 15l4-8 4 11 4-14 3 9h3',no:'M6 6l12 12M18 6L6 18',mic:'M12 3a3 3 0 0 1 3 3v5a3 3 0 0 1-6 0V6a3 3 0 0 1 3-3zM6 11a6 6 0 0 0 12 0M12 17v4',play:'M8 5l11 7-11 7z',back:'M15 5l-7 7 7 7',go:'M5 12h14M13 6l6 6-6 6',vol:'M4 9.5v5h3.5L12 18.5v-13L7.5 9.5zM15.5 9a4.5 4.5 0 0 1 0 6M18 6.5a8 8 0 0 1 0 11',mut:'M4 9.5v5h3.5L12 18.5v-13L7.5 9.5zM16 9.5l5 5M21 9.5l-5 5'};
const ic=n=>`<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="${P[n]}"/></svg>`;
const calme=matchMedia('(prefers-reduced-motion:reduce)').matches;
let toastT;const toast=m=>{const t=$('toast');t.textContent=m;t.classList.add('on');clearTimeout(toastT);toastT=setTimeout(()=>t.classList.remove('on'),4000)};
const mmss=s=>Math.floor(s/60)+':'+String(Math.floor(s%60)).padStart(2,'0');

/* ---------- Dialogue avec Python (protocole des composants Streamlit) ---------- */
let config={youtube:false,ia:false},attente=null,minuteur;
const poster=(type,x)=>window.parent.postMessage({isStreamlitMessage:true,type,...x},'*');
function demander(genre,x,surReponse){const id=Date.now().toString(36)+Math.random().toString(36).slice(2,8);
  attente={id,genre,surReponse};clearTimeout(minuteur);
  minuteur=setTimeout(()=>recevoir({id,erreur:'The server is taking too long. Please try again.'}),75000);
  poster('streamlit:setComponentValue',{dataType:'json',value:{id,genre,...x}})}
function recevoir(r){if(!r||!attente||r.id!==attente.id)return;clearTimeout(minuteur);const a=attente;attente=null;a.surReponse(r)}
addEventListener('message',e=>{if(e.source!==window.parent||e.data?.type!=='streamlit:render')return;
  const a=e.data.args||{};if(a.config){config=a.config;noter();if(config.youtube)chargerYT().catch(()=>{})}recevoir(a.reponse)});

/* ---------- Mémoire du navigateur ---------- */
const store={get(k,d){try{return JSON.parse(localStorage.getItem('fredon2.'+k))??d}catch{return d}},set(k,v){try{localStorage.setItem('fredon2.'+k,JSON.stringify(v))}catch{}}};
let likes=store.get('likes',[]);
const nom=t=>t.artiste+' - '+t.titre;

/* ---------- Lecture : YouTube ou fichier audio (Audius) ---------- */
const audio=new Audio;audio.preload='auto';
let yt=null,ytPret=null,muet=false,joue=false,jeton=0;
function chargerYT(){return ytPret??=new Promise((ok,ko)=>{
  const s=document.createElement('script');s.src='https://www.youtube.com/iframe_api';s.onerror=()=>{ytPret=null;ko(Error('youtube'))};
  window.onYouTubeIframeAPIReady=()=>ok();document.head.append(s)})}
const lecteur={
  async lancer(t){const j=++jeton;joue=true;audio.pause();
    if(t.source=='audius'){$('yt').hidden=true;yt?.stopVideo?.();audio.src=t.son;audio.muted=muet;
      try{await audio.play()}catch(e){if(j==jeton&&e.name!='AbortError')etatLecture(false,e.name!='NotAllowedError')}return}
    placerYT();$('yt').hidden=false;
    try{await chargerYT()}catch{if(j==jeton){toast('The YouTube player is blocked by your network or an extension.');etatLecture(false)}return}
    if(j!=jeton)return;
    if(yt?.loadVideoById){yt.loadVideoById(t.id);surveiller()}
    else if(!yt)yt=new YT.Player('ytin',{videoId:t.id,playerVars:{autoplay:1,playsinline:1,rel:0,origin:location.origin,hl:'en'},events:{
      onReady:()=>{if(muet)yt.mute();surveiller();const c=cartes[cur];if(c?.t.source=='youtube'&&c.t.id!=t.id)yt.loadVideoById(c.t.id);else yt.playVideo()},
      onStateChange:e=>{if(cartes[cur]?.t.source!='youtube')return;if(e.data==1)etatLecture(true);else if(e.data==2){if(performance.now()-essai<900)sansSon(true);else etatLecture(false)}else if(e.data==0)aller(1)},
      onAutoplayBlocked:()=>sansSon(),
      onError:()=>{if(cartes[cur]?.t.source=='youtube')etatLecture(false,true)}}});
  },
  bascule(){const c=cartes[cur];if(!c)return;if(c.t.source=='audius'){if(audio.paused){audio.play().catch(()=>{});etatLecture(true)}else{audio.pause();etatLecture(false)}}
    else if(joue)yt?.pauseVideo?.();else yt?.playVideo?.()},
  /* pendant le clic : débloque le son du lecteur audio et prépare celui de YouTube */
  amorcer(){if(config.youtube)chargerYT().catch(()=>{});if(!audio.src){audio.src='data:audio/wav;base64,UklGRiQAAABXQVZFZm10IBAAAAABAAEAQB8AAEAfAAABAAgAZGF0YQAAAAA=';audio.play().catch(()=>{})}},
  avancer(t,s){if(t.source=='audius'){try{audio.currentTime=s}catch{}}else yt?.seekTo?.(s,true)},
  stop(){jeton++;joue=false;audio.pause();try{yt?.stopVideo?.()}catch{}clearTimeout(garde);$('son').hidden=true;$('yt').hidden=true},
  muet(){muet=!muet;audio.muted=muet;muet?yt?.mute?.():yt?.unMute?.();return muet},
  temps(t){if(t.source=='audius')return[audio.currentTime||0,audio.duration||t.duree];return[yt?.getCurrentTime?.()||0,yt?.getDuration?.()||t.duree]}
};
/* Certains navigateurs (Safari surtout) interdisent de lancer une vidéo avec le son.
   Dans ce cas elle démarre quand même, muette, et le son revient au premier toucher. */
let coupe=false,refus=false,essai=-9999,rendu=-9999,garde;
function sansSon(refuse){if(cartes[cur]?.t.source!='youtube'||!yt?.mute)return;if(refuse)refus=true;coupe=true;essai=-9999;yt.mute();yt.playVideo();
  if(!muet){$('son').textContent=refus?'Tap the video for sound':'Tap for sound';$('son').hidden=false}}
function surveiller(){clearTimeout(garde);garde=setTimeout(()=>{const e=yt?.getPlayerState?.();if(!coupe&&joue&&cartes[cur]?.t.source=='youtube'&&(e==-1||e==5)&&!(yt.getCurrentTime()>0))sansSon()},4000)}
function rendreSon(){if(!coupe||refus)return;coupe=false;$('son').hidden=true;if(muet)return;essai=rendu=performance.now();yt.unMute();yt.setVolume?.(100)}
addEventListener('click',e=>{if(!e.target.closest?.('#mute'))rendreSon()},true);
addEventListener('touchend',e=>{if(!e.target.closest?.('#mute'))rendreSon()},true);
setInterval(()=>{if(coupe&&yt?.isMuted&&!yt.isMuted()){coupe=refus=false;$('son').hidden=true}},500);
audio.onended=()=>{if(cartes[cur]?.t.source=='audius')aller(1)};audio.onerror=()=>{if(cartes[cur]?.t.source=='audius'&&audio.src)etatLecture(false,true)};
let rates=0;audio.onplaying=()=>{if(cartes[cur]?.t.source=='audius')etatLecture(true)};
function etatLecture(oui,casse){joue=oui;const c=cartes[cur];if(!c)return;c.el.classList.toggle('paused',!oui&&!casse);
  if(oui)rates=0;
  if(casse){if(++rates>4){c.el.classList.add('paused');toast('No song will start. Check your connection or your ad blocker.');return}toast('This song isn’t available here, skipping.');setTimeout(()=>cartes[cur]==c&&aller(1),900)}}
/* le lecteur vit dans la zone qui défile : il suit sa carte sans être recouvert */
function placerYT(){const c=cartes[cur];if(!c)return;const h=sc.clientHeight,v=$('yt'),lh=Math.min(innerWidth*.94,innerHeight*.66,820)*9/16;
  const haut=Math.max(72,h*(innerWidth<700?.28:.36)-lh/2);sc.style.setProperty('--vt',haut+'px');v.style.top=c.el.offsetTop+haut+'px';$('son').style.top=haut+lh+12+'px'}

/* ---------- Fil ---------- */
let cartes=[],cur=-1,q='',themes=[],resume='',nuances=[],fin=false,t0=0,temps=0,passes=[];
const sc=$('scroll'),liste=$('list');
const oeil=new IntersectionObserver(es=>{for(const e of es)if(e.isIntersecting&&e.intersectionRatio>.6){const i=cartes.findIndex(c=>c.el==e.target);if(i>=0&&i!=cur)activer(i)}},{root:sc,threshold:[.61]});
const aime=t=>likes.some(x=>x.id==t.id);
function ajouter(t){const el=document.createElement('article');el.className='card '+(t.source=='youtube'?'yt':'');
  const g=[...t.id].reduce((a,c)=>a*31+c.charCodeAt(0)|0,7)>>>0;
  /* le thème principal une carte sur deux, les autres entre-temps */
  const n=cartes.length,k=themes.length>1&&n%2?themes[1+(n>>1)%(themes.length-1)]:themes[0],c={t,el,graine:g%97,theme:THEMES[k]};
  c.theme.c.forEach((x,i)=>el.style.setProperty('--c'+i,x));
  const im=https(t.image),lien=https(t.lien);
  el.innerHTML=`<canvas aria-hidden="true"></canvas>${im?`<img class="${t.source=='youtube'?'video':'cover'}" alt="" src="${esc(im)}">`:''}<button class="tap" type="button" aria-label="Play or pause"></button><div class="pp">${ic('play')}</div>
  <div class="info"><h2>${esc(t.titre)}</h2><p class="by">${esc(t.artiste)}, ${mmss(t.duree)}</p><p class="why">${esc(resume||`For “${q}”`)}</p>${lien?`<a href="${esc(lien)}" target="_blank" rel="noopener">Open on ${t.source=='youtube'?'YouTube':'Audius'}</a>`:''}</div>
  <div class="rail"><button type="button" data-a="like" aria-pressed="${aime(t)}"><span>${ic('heart')}</span><b>Like</b></button><button type="button" data-a="soft"><span>${ic('down')}</span><b>Softer</b></button><button type="button" data-a="hard"><span>${ic('up')}</span><b>Stronger</b></button><button type="button" data-a="no"><span>${ic('no')}</span><b>Not for me</b></button></div><div class="bar" role="slider" tabindex="0" aria-label="Position in the song" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0"><i></i><u></u><em></em></div>`;
  c.bar=el.querySelector('.bar');glisser(c);el.querySelector('img')?.addEventListener('error',e=>e.target.remove());
  let tp=0,tm;el.querySelector('.tap').onclick=e=>{const n=performance.now();if(n-rendu<400)return;/* ce toucher a rendu le son */if(n-tp<290&&e.detail){clearTimeout(tm);tp=0;liker(c,true,e)}else{tp=n;tm=setTimeout(()=>lecteur.bascule(),e.detail?290:0)}};
  el.querySelector('.rail').onclick=e=>{const a=e.target.closest('button')?.dataset.a;if(a=='like')liker(c);else if(a=='no'){passes.push(nom(t));aller(1)}else if(a)nuancer(a=='soft'?'softer':'more intense')};
  liste.append(el);cartes.push(c);oeil.observe(el)}
/* barre de lecture : toucher ou glisser pour changer de moment */
function montrer(c,p,s,d){c.bar.children[0].style.transform=`scaleX(${p})`;c.bar.children[1].style.left=`calc(16px + (100% - 32px) * ${p})`;
  const v=Math.round(p*100);if(c.pct!==v){c.pct=v;c.bar.setAttribute('aria-valuenow',v);c.bar.setAttribute('aria-valuetext',mmss(s)+' of '+mmss(d))}}
function sauter(c,s){const d=lecteur.temps(c.t)[1];if(!d||c!=cartes[cur])return;s=clamp(s,0,Math.max(0,d-1));lecteur.avancer(c.t,s);
  /* le lecteur met un instant à suivre : on garde la position choisie en attendant */
  c.vise=s;c.jusqua=performance.now()+900;montrer(c,s/d,s,d)}
function glisser(c){const b=c.bar,bulle=b.children[2];
  const ici=e=>{const r=b.getBoundingClientRect(),d=lecteur.temps(c.t)[1]||0,p=clamp((e.clientX-r.left-16)/(r.width-32));c.vise=p*d;montrer(c,p,c.vise,d);$('feed').classList.add('seek');
    bulle.textContent=mmss(c.vise)+' / '+mmss(d);bulle.style.left=clamp(e.clientX-r.left,64,r.width-64)+'px'};
  b.onpointerdown=e=>{if(c!=cartes[cur]||e.button)return;c.tire=true;try{b.setPointerCapture(e.pointerId)}catch{}b.classList.add('on');ici(e)};
  b.onpointermove=e=>{if(c.tire)ici(e)};
  b.onpointerup=e=>{if(!c.tire)return;ici(e);c.tire=false;b.classList.remove('on');$('feed').classList.remove('seek');sauter(c,c.vise)};
  b.onpointercancel=()=>{c.tire=false;$('feed').classList.remove('seek');b.classList.remove('on')}}
const contexte=()=>({q,nuances,vus:cartes.map(c=>c.t.id),deja:cartes.slice(-10).map(c=>nom(c.t)),aimes:likes.slice(0,6).map(nom),passes:passes.slice(-6)});
function suite(){if(attente||fin||cartes.length-cur>4)return;
  demander('suite',contexte(),r=>{if(r.erreur){toast(r.erreur);fin=true;return}fin=!r.titres.length;if(r.avis)toast(r.avis);if(r.resume)resume=r.resume;r.titres.forEach(ajouter)})}
function nuancer(n,voix){if(cur<0)return;const depart=cur;toast(voix?'Got it, one moment…':`Looking for: ${n}…`);
  demander('suite',{...contexte(),nuance:n,...(voix||{})},r=>{if(r.erreur||!r.titres.length){toast(r.erreur||'Nothing found that way. Try other words.');return}
    if(r.nuance){nuances=[...nuances,r.nuance].slice(-5);if(voix)toast('Now playing: '+r.nuance)}
    fin=false;if(r.themes.length)themes=r.themes;if(r.resume)resume=r.resume;if(r.avis)toast(r.avis);
    /* les morceaux déjà prévus laissent la place aux nouveaux */
    for(const c of cartes.splice(cur+1)){oeil.unobserve(c.el);c.el.remove()}
    const suivre=cur==depart;r.titres.forEach(ajouter);if(suivre)aller(1)})}
function activer(i){const av=cartes[cur];if(av&&i>cur&&performance.now()-t0<5000&&!aime(av.t))passes.push(nom(av.t));
  cur=i;t0=performance.now();const c=cartes[i];
  cartes.forEach((x,j)=>{const cv=x.el.querySelector('canvas');if(Math.abs(j-i)<2)x.cv=cv;else{x.cv=null;if(cv.width>1)cv.width=cv.height=1}x.el.classList.remove('paused')});
  requestAnimationFrame(()=>cartes.forEach(x=>(x!=c||calme)&&x.cv&&peindre(x,2,.2)));
  placerYT();lecteur.lancer(c.t);suite()}
function aller(d){const c=cartes[cur+d];if(c)c.el.scrollIntoView({behavior:calme?'auto':'smooth'});else if(d>0){toast(fin?'That’s all for this request. Change a word at the top to start again.':'More on the way…');suite()}}
function liker(c,seul,e){const deja=aime(c.t);if(e){const b=document.createElement('div'),r=c.el.getBoundingClientRect();b.className='burst';b.innerHTML=ic('heart');b.style.left=e.clientX-r.left+'px';b.style.top=e.clientY-r.top+'px';c.el.append(b);setTimeout(()=>b.remove(),850)}
  if(deja&&seul)return;likes=deja?likes.filter(x=>x.id!=c.t.id):[c.t,...likes];store.set('likes',likes);compter();marquer()}
const marquer=()=>cartes.forEach(c=>c.el.querySelector('[data-a=like]').setAttribute('aria-pressed',aime(c.t)));

function vider(){rates=0;lecteur.stop();cartes.forEach(c=>oeil.unobserve(c.el));cartes=[];cur=-1;fin=false;passes=[];nuances=[];sc.scrollTop=0}
function ouvrirFil(msg){vider();liste.innerHTML=`<div class="wait">${esc(msg)}</div>`;$('home').hidden=true;$('feed').hidden=false;sc.focus({preventScroll:true})}
function lancer(texte,x){texte=(texte||'').trim();if(!texte&&!x){dire('Give me at least one word: a style, a mood, a moment.');$('q').focus();return}
  lecteur.amorcer();ouvrirFil(x?'Listening back…':'Finding your songs…');$('q2').value=texte;
  demander(x?'voix':'texte',x||{q:texte},r=>{if(r.erreur){accueil();dire(r.erreur);return}
    q=r.q;$('q').value=$('q2').value=q;resume=r.resume;themes=r.themes.length?r.themes:Object.keys(THEMES).filter(k=>k!='noel').sort(()=>Math.random()-.5).slice(0,3);
    liste.innerHTML='';if(r.avis)toast(r.avis);r.titres.forEach(ajouter)})}
function accueil(){attente=null;clearTimeout(minuteur);vider();liste.innerHTML='';$('feed').hidden=true;$('home').hidden=false}
function image(ms){requestAnimationFrame(image);const c=cartes[cur];if(!c)return;if(!c.tire){const[a,b]=lecteur.temps(c.t),x=performance.now()<c.jusqua?c.vise:a;montrer(c,b?clamp(x/b):0,x,b||0)}
  if(joue)temps+=Math.min(.05,(ms-(image.p||ms))/1000);image.p=ms;if(!calme)peindre(c,temps,joue?.3+.3*Math.abs(Math.sin(temps*3.4))**4:.12)}
requestAnimationFrame(image);
addEventListener('resize',()=>{if(cur<0)return;placerYT();cartes[cur].el.scrollIntoView();cartes.forEach(c=>c.cv&&peindre(c,temps,.2))});

/* ---------- Micro : enregistré puis transcrit par Groq, sinon par le navigateur ---------- */
const SR=window.SpeechRecognition||window.webkitSpeechRecognition;let arretMicro=null;
const dire=m=>$('say').textContent=m;
const INVITE='Make it… more guitar, in French';
const micro=on=>{$('mic').classList.toggle('on',on);$('micl').textContent=on?'Tap to finish':'Say it'};
/* Écoute une phrase. fini reçoit {audio, mime} (transcrit par Groq) ou {texte} (reconnu par le navigateur). */
async function ecouter({etat,message,fini,pendant=()=>{}}){if(arretMicro){arretMicro();return}
  const relancer=joue;const reprendre=()=>{if(relancer&&!joue&&cur>=0)lecteur.bascule()};
  if(config.ia&&navigator.mediaDevices&&window.MediaRecorder){
    if(relancer)lecteur.bascule();
    let flux;try{flux=await navigator.mediaDevices.getUserMedia({audio:true})}catch(e){reprendre();message(e.name=='NotFoundError'?'No microphone found. Type your request.':'Microphone blocked. Allow it in your browser, or type.');return}
    const m=new MediaRecorder(flux),bouts=[];let garde,parle=false,muetDepuis=0;m.ondataavailable=e=>bouts.push(e.data);
    m.onstop=()=>{clearTimeout(garde);clearInterval(veille);son.close();flux.getTracks().forEach(t=>t.stop());arretMicro=null;etat(false);reprendre();
      const f=new FileReader;f.onload=()=>fini({audio:f.result.split(',')[1],mime:m.mimeType||'audio/webm'});f.readAsDataURL(new Blob(bouts,{type:m.mimeType}))};
    /* s'arrête seul après un silence */
    const son=new AudioContext,an=son.createAnalyser(),d=new Uint8Array(an.fftSize);son.createMediaStreamSource(flux).connect(an);
    const veille=setInterval(()=>{an.getByteTimeDomainData(d);const v=Math.max(...d)-128;if(v>14){parle=true;muetDepuis=0}else if(parle&&(muetDepuis+=100)>1500&&m.state=='recording')m.stop()},100);
    garde=setTimeout(()=>m.state=='recording'&&m.stop(),12000);arretMicro=()=>m.state=='recording'&&m.stop();m.start();etat(true);return}
  if(!SR){message('This browser can’t listen without the Groq key. Type your request.');return}
  if(relancer)lecteur.bascule();
  const r=new SR;r.lang=navigator.language||'en-US';r.interimResults=true;let texte='';arretMicro=()=>r.stop();
  r.onresult=e=>{texte=[...e.results].map(x=>x[0].transcript).join(' ').trim();pendant(texte)};
  r.onerror=e=>message(e.error=='not-allowed'?'Microphone blocked. Allow it in your browser, or type.':e.error=='no-speech'?'I didn’t hear anything. Try again?':'The microphone isn’t responding. Type your request.');
  r.onend=()=>{arretMicro=null;etat(false);reprendre();if(texte)fini({texte})};
  try{r.start();etat(true)}catch{arretMicro=null;reprendre()}}
$('mic').onclick=()=>ecouter({etat:on=>{micro(on);if(on)dire('Speak now. Your feed starts when you finish.')},message:dire,pendant:t=>$('q').value=t,fini:x=>{lecteur.amorcer();x.texte?lancer(x.texte):lancer('',x)}});

/* ---------- Préciser le fil en cours, à l'écrit ou à l'oral ---------- */
$('adjm').onclick=()=>ecouter({etat:on=>{$('adj').classList.toggle('on',on);$('qa').placeholder=on?'Listening…':INVITE},message:toast,pendant:t=>$('qa').value=t,fini:x=>{$('qa').value='';nuancer(x.texte||'',x.texte?null:x)}});
$('adj').onsubmit=e=>{e.preventDefault();const t=$('qa').value.trim();if(!t){$('qa').focus();return}$('qa').value='';$('qa').blur();nuancer(t)};
$('adjc').innerHTML=['more guitar','in French','older songs','no vocals','sadder','more upbeat'].map(x=>`<button type="button">${x}</button>`).join('');
/* pointerdown : la puce agit avant que le champ ne perde le focus et ne la masque */
$('adjc').onpointerdown=e=>e.preventDefault();
$('adjc').onclick=e=>{const b=e.target.closest('button');if(b){$('qa').blur();b.blur();nuancer(b.textContent)}};

/* ---------- Mes titres ---------- */
const compter=()=>document.querySelector('.lib span').textContent='My songs'+(likes.length?` (${likes.length})`:'');
function dessinerTitres(){$('libc').innerHTML=likes.length?`<ul>${likes.map((x,i)=>`<li><button type="button" data-p="${i}"><i style="background:#ffc9dc"></i><span><b>${esc(x.titre)}</b><small>${esc(x.artiste)}, ${mmss(x.duree)}</small></span></button><button type="button" data-d="${i}" aria-label="Remove ${esc(x.titre)}">${ic('no')}</button></li>`).join('')}</ul>`:'<p>Nothing yet. Double-tap a song to keep it here.</p>';
  likes.forEach((x,i)=>{const u=https(x.image);if(u)$('libc').querySelector(`[data-p="${i}"] i`).style.background=`#ffc9dc center/cover url("${encodeURI(u).replace(/"/g,'%22')}")`})}
document.querySelectorAll('[data-lib]').forEach(b=>b.onclick=()=>{dessinerTitres();$('lib').showModal()});
$('libx').onclick=()=>$('lib').close();
$('lib').onclick=e=>{if(e.target==$('lib'))return $('lib').close();const b=e.target.closest('button');if(!b)return;
  if(b.dataset.d){likes.splice(+b.dataset.d,1);store.set('likes',likes);compter();dessinerTitres();marquer()}
  else if(b.dataset.p){$('lib').close();const i=+b.dataset.p;ouvrirFil('');liste.innerHTML='';attente=null;q='Songs like the ones I liked';resume='A song you liked';themes=['pop','soul','jazz'];fin=true;$('q2').value='';[...likes.slice(i),...likes.slice(0,i)].forEach(ajouter)}};

/* ---------- Commandes ---------- */
$('back').innerHTML=ic('back');$('re').querySelector('button').innerHTML=ic('go');$('mute').innerHTML=ic('vol');$('libb').innerHTML=ic('heart');$('libx').innerHTML=ic('no');$('adjm').innerHTML=ic('mic');$('adj').lastElementChild.innerHTML=ic('go');$('prec').innerHTML=$('suiv').innerHTML=ic('go');
$('ideas').innerHTML=['Christmas music','Rainy day in bed','Running without stopping','Dinner with friends','90s hip-hop','Late-night coding'].map(x=>`<button type="button">${x}</button>`).join('');
$('ideas').onclick=e=>{const b=e.target.closest('button');if(b)lancer(b.textContent)};
$('ask').onsubmit=e=>{e.preventDefault();lancer($('q').value)};
$('q').onkeydown=e=>{if(e.key=='Enter'&&!e.shiftKey&&!e.isComposing){e.preventDefault();lancer($('q').value)}};
$('re').onsubmit=e=>{e.preventDefault();$('q2').blur();if($('q2').value.trim())lancer($('q2').value)};
$('back').onclick=accueil;$('prec').onclick=()=>aller(-1);$('suiv').onclick=()=>aller(1);
$('mute').onclick=()=>{if(coupe&&!muet){rendreSon();return}const m=lecteur.muet();$('mute').innerHTML=ic(m?'mut':'vol');$('mute').setAttribute('aria-label',m?'Unmute':'Mute')};
addEventListener('keydown',e=>{if($('feed').hidden||$('lib').open||e.target.closest('input,textarea')||e.ctrlKey||e.metaKey||e.altKey)return;const k=e.key.toLowerCase();
  if(k=='arrowdown'||k=='j')aller(1);else if(k=='arrowup'||k=='k')aller(-1);else if((k=='arrowright'||k=='arrowleft')&&cartes[cur]){const c=cartes[cur];sauter(c,(performance.now()<c.jusqua?c.vise:lecteur.temps(c.t)[0])+(k=='arrowright'?5:-5))}else if(k==' '&&!e.target.closest('button,a'))lecteur.bascule();else if(k=='l'&&cartes[cur])liker(cartes[cur]);else if(k=='m')$('mute').click();else return;e.preventDefault()});
function noter(){$('src').textContent=config.youtube?(config.ia?'Full songs, played on YouTube and picked by AI to match your request.':'Full songs, played on YouTube. Add the Groq key so AI can understand moods.')
  :'Full songs by independent artists, played on Audius. Add the YouTube key for well-known songs'+(config.ia?'.':', and the Groq key for AI.')}
$('qa').placeholder=INVITE;compter();poster('streamlit:componentReady',{apiVersion:1});poster('streamlit:setFrameHeight',{height:innerHeight||800});
}
'''


def dossier():
    """Écrit les fichiers une fois par version et renvoie leur dossier."""
    version = hashlib.sha256("".join(FICHIERS.values()).encode()).hexdigest()[:12]
    cible = Path(tempfile.gettempdir()) / f"fredon-{version}"
    cible.mkdir(exist_ok=True)
    for nom, texte in FICHIERS.items():
        if not (cible / nom).exists() or (cible / nom).read_text(encoding="utf-8") != texte:
            (cible / nom).write_text(texte, encoding="utf-8")
    return str(cible)
