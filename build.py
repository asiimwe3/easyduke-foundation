import re
#!/usr/bin/env python3
"""
EasyDuke Foundation — site builder.

One source of truth for layout, navigation and content. Running this script
regenerates every page, the sitemap and the crawl files, so content changes are
made in one place instead of thirteen HTML files.

    python3 build.py

Design: white ground, forest green identity, controlled blue for actions, Segoe UI type
(Derick's org design system), mobile-first, accessible, no stock photography.
Content rule: nothing is invented. Registration numbers, reports, figures and
budgets appear as clearly labelled placeholders until they are confirmed.
"""

import html
import json
import os

BASE = "https://easydukefoundation.it.com"
ORG_NAME = "EasyDuke Foundation"
TAGLINE = "Building Better Communities. Creating Sustainable Opportunities."
MOTTO = "Ensigo yo mwoyo"
PHONE = "+256 783 092936"
PHONE2 = "+256 756 514 770"
TEL = "+256783092936"
EMAIL = "easydukespecialhire@gmail.com"
WHATSAPP = "https://wa.me/256783092936"
MAPS = "https://g.co/kgs/s8sKwhC"
ADDRESS = "Fort Portal–Kamwenge Road, Fort Portal, Western Uganda"
YEAR = "2026"

# ─────────────────────────────────────────────────────────────── stylesheet
HERO_JS = """<script>
(function(){
  var box=document.getElementById('hero-slides'); if(!box) return;
  var imgs=[].slice.call(box.querySelectorAll('.slide')),
      dots=[].slice.call(box.querySelectorAll('.dot')),
      i=0, timer=null, paused=false,
      still=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function show(n){
    i=(n+imgs.length)%imgs.length;
    imgs.forEach(function(im,k){ im.classList.toggle('on',k===i); });
    dots.forEach(function(d,k){ d.classList.toggle('on',k===i); d.setAttribute('aria-selected',k===i?'true':'false'); });
  }
  function start(){ if(still||timer) return; timer=setInterval(function(){ if(!paused) show(i+1); },6000); }
  function stop(){ if(timer){ clearInterval(timer); timer=null; } }
  dots.forEach(function(d){ d.addEventListener('click',function(){ show(+d.dataset.i); }); });
  box.addEventListener('mouseenter',function(){ paused=true; });
  box.addEventListener('mouseleave',function(){ paused=false; });
  box.addEventListener('focusin',function(){ paused=true; });
  box.addEventListener('focusout',function(){ paused=false; });
  document.addEventListener('visibilitychange',function(){ if(document.hidden){ stop(); } else { start(); } });
  start();
})();
</script>"""

CSS = """
:root{
  --navy:#0b2233; --navy-2:#123449; --navy-3:#1a4661;
  --green:#1f7a4d; --green-l:#2f9d63; --green-soft:#e8f3ed;
  --gold:#c9a227; --gold-l:#e2c05a;
  --bg:#f7f9f8; --card:#ffffff; --text:#12232e; --muted:#5b6b75;
  --border:#dde7e2; --radius:10px;
  --shadow:0 1px 2px rgba(11,34,51,.05),0 10px 30px rgba(11,34,51,.06);
  --shadow-lg:0 2px 6px rgba(11,34,51,.06),0 24px 60px rgba(11,34,51,.12);
  --maxw:1180px; --narrow:70ch;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--text);
  font-family:"Segoe UI","Inter",-apple-system,BlinkMacSystemFont,Arial,sans-serif;
  font-size:16.5px;line-height:1.7;-webkit-font-smoothing:antialiased}
img{max-width:100%;display:block}
a{color:var(--green);text-decoration:none}
a:hover{text-decoration:underline}
h1,h2,h3,h4{line-height:1.18;letter-spacing:-.02em;margin:0 0 14px;color:var(--navy);font-weight:600}
h1{font-size:clamp(30px,4.6vw,54px);letter-spacing:-.03em}
h2{font-size:clamp(24px,3vw,36px)}
h3{font-size:20px}
p{margin:0 0 15px}
.wrap{max-width:var(--maxw);margin:0 auto;padding:0 22px}
.narrow{max-width:var(--narrow)}
.muted{color:var(--muted)}
.lead{font-size:clamp(17px,2vw,20px);color:#33454f}
.skip{position:absolute;left:-9999px;top:0;background:var(--green);color:#fff;padding:12px 18px;z-index:200;border-radius:0 0 8px 0}
.skip:focus{left:0}
:focus-visible{outline:3px solid var(--gold);outline-offset:2px}

/* utility strip */
.utility{background:var(--un-blue);color:#06263D;font-size:12.5px;letter-spacing:.02em}
.utility .wrap{display:flex;justify-content:space-between;align-items:center;gap:14px;padding:7px 22px}
.utility a{color:#06263D;font-weight:700;margin-left:16px}
.utility a:hover{opacity:1;text-decoration:underline}
@media(max-width:760px){.utility .u-links{display:none}.utility .wrap{justify-content:center;padding:6px 16px}}

/* header */
header.site{position:sticky;top:0;z-index:60;background:rgba(255,255,255,.96);
  backdrop-filter:blur(10px);border-bottom:1px solid var(--border)}
.bar{display:flex;align-items:center;gap:16px;min-height:74px}
.brand{display:flex;align-items:center;gap:11px;color:var(--navy)}
.brand:hover{text-decoration:none}
.mark{width:44px;height:44px;border-radius:50%;object-fit:cover;flex:0 0 auto;background:#fff;box-shadow:0 0 0 1px rgba(27,94,32,.14)}
.mark::before{content:"";position:absolute;inset:9px 10px 9px 9px;border-radius:50% 50% 4px 50%;
  border:2.5px solid var(--gold-l);border-bottom-color:transparent;border-left-color:transparent;transform:rotate(45deg)}
.brand b{display:block;font-size:17px;font-weight:600;letter-spacing:-.01em;line-height:1.15}
.motto-line{font-family:Georgia,serif;font-style:italic;font-size:20px;color:var(--gold-l);margin:0 0 8px}
.hero-motto{font-family:Georgia,serif;font-style:italic;font-size:clamp(1.05rem,2.2vw,1.35rem);color:var(--gold-l);margin:0 0 14px;letter-spacing:.01em}
.brand small{display:block;font-size:9.5px;letter-spacing:.2em;text-transform:uppercase;color:var(--muted);font-weight:500}
nav.main{margin-left:auto;display:flex;align-items:center;gap:2px;flex-wrap:wrap}
nav.main a{color:#2b3f4a;font-size:14.5px;font-weight:500;padding:9px 11px;border-radius:8px}
nav.main a:hover{background:var(--green-soft);color:var(--green);text-decoration:none}
nav.main a[aria-current="page"]{color:var(--navy);background:transparent;font-weight:700;box-shadow:inset 0 -3px 0 var(--un-blue)}
nav.main a.donate{background:var(--blue);color:#fff;font-weight:700;padding:10px 20px;margin-left:10px;border-radius:2px;letter-spacing:.01em}
nav.main a.donate:hover{background:var(--blue-d);color:#fff}
nav.main a.donate:hover{background:var(--gold-l);color:#231a02}
.menu-toggle{display:none;margin-left:auto;width:44px;height:40px;border:1px solid var(--border);
  background:#fff;border-radius:9px;font-size:18px;color:var(--navy);cursor:pointer}

/* buttons */
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;
  background:var(--green);color:#fff;font-weight:600;font-size:15px;padding:13px 24px;
  border-radius:var(--radius);border:1px solid transparent;cursor:pointer;
  transition:transform .16s ease,background .16s ease,box-shadow .16s ease;text-align:center}
.btn:hover{background:var(--blue-dark);color:#fff;text-decoration:none;box-shadow:var(--shadow)}
.btn.gold{background:var(--gold);color:#241a02}
.btn.gold:hover{background:var(--gold-l);color:#241a02}
.btn.ghost{background:transparent;color:var(--navy);border-color:#B9C6D0}
.btn.ghost:hover{background:#fff;border-color:var(--green);color:var(--green)}
.btn.on-dark{background:transparent;color:#fff;border-color:rgba(255,255,255,.5)}
.btn.on-dark:hover{background:rgba(255,255,255,.12);color:#fff;border-color:#fff}
.btn.small{padding:9px 16px;font-size:14px}

/* hero */
.hero{position:relative;overflow:hidden;background:var(--navy);color:#fff}
.hero .shot{position:absolute;inset:0}
.hero .shot img{width:100%;height:100%;object-fit:cover;opacity:.42}
.hero .veil{position:absolute;inset:0;background:
  rgba(20,58,44,.66)}
.hero .inner{position:relative;padding:82px 22px 74px;max-width:var(--maxw);margin:0 auto}
.kicker{display:inline-flex;align-items:center;gap:9px;font-size:11.5px;font-weight:600;
  letter-spacing:.2em;text-transform:uppercase;color:var(--gold-l);margin-bottom:18px}
.kicker::before{content:"";width:26px;height:2px;background:var(--un-blue)}
.hero h1{color:#fff;max-width:24ch;margin-bottom:16px}
.hero h1 em{font-style:normal;color:#7FD3F0}
.hero .lead{color:#d7e3ea;max-width:60ch;margin-bottom:26px}
.hero-actions{display:flex;gap:12px;flex-wrap:wrap}
.shot.slides{position:relative;overflow:hidden}
.shot.slides .slide{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity 1.1s ease}
.shot.slides .slide.on{opacity:1}
.slide-dots{position:absolute;left:0;right:0;bottom:18px;display:flex;gap:9px;justify-content:center;z-index:3}
.slide-dots .dot{width:34px;height:5px;padding:0;border:0;border-radius:3px;background:rgba(255,255,255,.45);cursor:pointer;transition:background .2s ease,width .2s ease}
.slide-dots .dot:hover{background:rgba(255,255,255,.8)}
.slide-dots .dot.on{background:#fff;width:52px}
.slide-dots .dot:focus-visible{outline:2px solid #fff;outline-offset:3px}
@media (prefers-reduced-motion: reduce){.shot.slides .slide{transition:none}}
.hero-facts{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;margin-top:46px;
  background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.16);border-radius:var(--radius);overflow:hidden}
.hero-facts div{background:rgba(8,28,42,.55);padding:16px 18px}
.hero-facts b{display:block;font-size:22px;font-weight:700;color:#fff;letter-spacing:-.02em}
.hero-facts span{font-size:12.5px;color:#b9cbd5}

/* page header (inner pages) */
.phead{background:#fff;color:var(--charcoal);padding:52px 0 44px;border-bottom:1px solid var(--border)}
.phead h1{color:var(--charcoal);max-width:26ch}
.phead p{color:var(--grey-2);max-width:66ch;margin:0}
.crumbs{font-size:13px;color:#9db4c1;margin-bottom:14px}
.crumbs a{color:#cfe0e8}

/* sections */
section{padding:68px 0}
section.tight{padding:46px 0}
section.alt{background:#fff;border-top:1px solid var(--border);border-bottom:1px solid var(--border)}
section.dark{background:var(--navy);color:#dbe6ec}
section.dark h2,section.dark h3{color:#fff}
section.dark p{color:#c3d3dc}
.eyebrow{font-size:12px;font-weight:600;letter-spacing:.18em;text-transform:uppercase;color:var(--green);margin-bottom:10px}
section.dark .eyebrow{color:var(--gold-l)}

/* grids */
.grid{display:grid;gap:20px}
.g2{grid-template-columns:repeat(2,1fr)}
.g3{grid-template-columns:repeat(3,1fr)}
.g4{grid-template-columns:repeat(4,1fr)}

/* cards */
.card{background:var(--card);border:1px solid var(--border);border-radius:var(--radius);
  padding:26px;box-shadow:var(--shadow);transition:transform .18s ease,box-shadow .18s ease,border-color .18s ease}
.card:hover{transform:translateY(-2px);box-shadow:var(--shadow-lg);border-color:var(--un-blue)}
.card p:last-child{margin-bottom:0}
.card .ico{width:44px;height:44px;border-radius:11px;display:grid;place-items:center;
  background:var(--green-soft);color:var(--green);font-weight:700;font-size:18px;margin-bottom:14px}
.tag{display:inline-block;font-size:11.5px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;
  color:var(--green);background:var(--green-soft);border-radius:999px;padding:4px 11px;margin-bottom:12px}

/* project cards with image */
.pcard{background:#fff;border:1px solid var(--border);border-radius:var(--radius);overflow:hidden;
  box-shadow:var(--shadow);display:flex;flex-direction:column;transition:transform .18s ease,box-shadow .18s ease}
.pcard:hover{transform:translateY(-3px);box-shadow:var(--shadow-lg)}
.pcard .thumb{aspect-ratio:16/9;overflow:hidden;background:var(--green-soft)}
.pcard .thumb img{width:100%;height:100%;aspect-ratio:16/9;object-fit:cover;object-position:center 45%}
.pcard:hover .thumb img{transform:none}
.pcard .body{padding:22px;display:flex;flex-direction:column;gap:8px;flex:1}
.pcard h3{margin:0}
.pcard p{font-size:15px;color:var(--muted);margin:0}
.pcard .more{margin-top:auto;padding-top:12px;font-weight:600;font-size:14.5px;color:var(--green)}

/* stats */
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.stat{background:#fff;border:1px solid var(--border);border-radius:var(--radius);padding:22px;box-shadow:var(--shadow)}
.stat b{display:block;font-size:34px;line-height:1.05;color:var(--navy);letter-spacing:-.03em}
.stat b.pending{font-size:15px;color:var(--muted);font-weight:500;letter-spacing:0}
.stat span{display:block;font-size:13.5px;color:var(--muted);margin-top:6px}
.stat .note{font-size:12px;color:#7A5B12;background:#FBF6E7;border-radius:6px;padding:3px 8px;display:inline-block;margin-top:10px}

/* lists */
ul.ticks{list-style:none;padding:0;margin:0 0 16px}
ul.ticks li{position:relative;padding-left:26px;margin:9px 0;color:#3c4d57}
ul.ticks li::before{content:"";position:absolute;left:0;top:9px;width:12px;height:7px;
  border-left:2.5px solid var(--green);border-bottom:2.5px solid var(--green);transform:rotate(-45deg)}
ul.ticks.gold li::before{border-color:var(--gold)}

/* split */
.split{display:grid;grid-template-columns:1.05fr .95fr;gap:34px;align-items:start}
.photo{margin:0;border-radius:var(--radius);overflow:hidden;border:1px solid var(--border);background:#fff;box-shadow:var(--shadow)}
.photo img{width:100%;height:auto;aspect-ratio:960/432;object-fit:cover}
.photo.tall img{aspect-ratio:3/4;object-position:center 35%}
.photo figcaption{padding:11px 15px;font-size:13px;color:var(--muted);border-top:1px solid var(--border)}
.photo-row{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:16px}

/* quote / story */
.story{background:#fff;border:1px solid var(--border);border-left:4px solid var(--gold);
  border-radius:var(--radius);padding:26px;box-shadow:var(--shadow)}
.story blockquote{margin:0 0 12px;font-size:17px;color:#2b3f4a;font-style:italic}
.story cite{font-size:13.5px;color:var(--muted);font-style:normal}

/* partner band */
.band{background:var(--green-soft);color:var(--charcoal);border:1px solid #cfe0d6;border-radius:4px;
  padding:42px;box-shadow:var(--shadow-lg)}
.band h2{color:var(--charcoal)}
.band p{color:var(--grey-2);max-width:62ch}
.band .hero-actions{margin-top:22px}

/* tables */
table.data{width:100%;border-collapse:collapse;font-size:15px;background:#fff;
  border:1px solid var(--border);border-radius:var(--radius);overflow:hidden}
table.data th,table.data td{text-align:left;padding:13px 15px;border-bottom:1px solid var(--border);vertical-align:top}
table.data th{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);background:#f2f7f4}
table.data tr:last-child td{border-bottom:0}
table.data td .pending{color:#9a6b00}

/* notice */
.notice{background:#FBF6E7;border:1px solid #EBD8A6;border-left:4px solid var(--gold);
  border-radius:var(--radius);padding:18px 20px;font-size:14.5px;color:#5d4a12}
.notice b{color:#3f3309}

/* forms */
form .field{margin-bottom:16px}
form label{display:block;font-size:13px;font-weight:600;color:var(--navy);margin-bottom:6px}
form input,form textarea,form select{width:100%;padding:12px 14px;border:1px solid #c9d6d0;
  border-radius:8px;font:inherit;font-size:15px;color:var(--text);background:#fff}
form input:focus,form textarea:focus,form select:focus{outline:2px solid rgba(47,157,99,.35);border-color:var(--green-l)}
form textarea{min-height:130px;resize:vertical}
.form-note{font-size:13px;color:var(--muted);margin-top:10px}

/* footer */
footer.site{background:var(--navy);color:#cfd8e3;padding:60px 0 26px;font-size:14.5px}
footer.site h4{color:#F7F6EF;font-size:12px;letter-spacing:.14em;text-transform:uppercase;margin:0 0 14px;font-weight:600}
footer.site a{color:#dfe6ee}
footer.site a:hover{color:var(--gold-l)}
footer.site ul{list-style:none;padding:0;margin:0;display:grid;gap:9px}
.foot-grid{display:grid;grid-template-columns:1.5fr 1fr 1fr 1.1fr;gap:30px}
footer.site .brand{color:#fff;margin-bottom:12px}
footer.site .brand small{color:#a9b8c9}
.legal{border-top:1px solid rgba(255,255,255,.14);margin-top:36px;padding-top:18px;
  display:flex;justify-content:space-between;gap:14px;flex-wrap:wrap;font-size:13px;color:#8ea6b4}

/* whatsapp float */
.wa{position:fixed;right:18px;bottom:18px;z-index:70;display:inline-flex;align-items:center;gap:9px;
  background:#25d366;color:#08300f;font-weight:600;font-size:14.5px;padding:12px 18px;
  border-radius:999px;box-shadow:0 10px 26px rgba(11,34,51,.28)}
.wa:hover{background:#1fbe5b;color:#08300f;text-decoration:none}

/* lightbox */
#lb{position:fixed;inset:0;background:rgba(6,20,30,.95);display:none;align-items:center;
  justify-content:center;padding:20px;z-index:90}
#lb.on{display:flex}
#lb img{max-width:100%;max-height:86vh;border-radius:8px;box-shadow:0 30px 80px rgba(0,0,0,.6)}
#lb button{position:absolute;background:rgba(255,255,255,.14);border:0;color:#fff;width:48px;height:48px;
  border-radius:50%;font-size:22px;cursor:pointer}
#lb #x{top:18px;right:18px}#lb #p{left:14px;top:50%;transform:translateY(-50%)}#lb #n{right:14px;top:50%;transform:translateY(-50%)}

/* reveal animation */
.reveal{opacity:0;transform:translateY(16px);transition:opacity .6s ease,transform .6s ease}
.reveal.in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){
  .reveal{opacity:1;transform:none;transition:none}
  html{scroll-behavior:auto}
  .card,.pcard,.btn{transition:none}
}

/* responsive */
@media (max-width:1000px){
  .g4{grid-template-columns:repeat(2,1fr)}
  .g3{grid-template-columns:repeat(2,1fr)}
  .stats{grid-template-columns:repeat(2,1fr)}
  .foot-grid{grid-template-columns:1fr 1fr}
  .hero-facts{grid-template-columns:repeat(2,1fr)}
  .split{grid-template-columns:1fr;gap:24px}
}
@media (max-width:780px){
  .menu-toggle{display:block}
  nav.main{display:none;position:absolute;left:0;right:0;top:100%;background:#fff;
    border-bottom:1px solid var(--border);box-shadow:var(--shadow);padding:10px 18px 18px;
    flex-direction:column;align-items:stretch;gap:2px}
  nav.main.open{display:flex}
  nav.main a{padding:13px 10px;border-bottom:1px solid var(--border)}
  nav.main a.donate{margin:10px 0 0;text-align:center;border-bottom:0}
  .g2,.g3,.g4,.stats{grid-template-columns:1fr}
  .hero .inner{padding:56px 22px 50px}
  section{padding:48px 0}
  .band{padding:28px}
  .foot-grid{grid-template-columns:1fr}
  .wa{right:12px;bottom:12px;padding:11px 15px;font-size:13.5px}
}

/* ============================================================
   EASYDUKE FOUNDATION — INSTITUTIONAL SYSTEM
   Clean, authoritative and blue-led, in the spirit of un.org:
   white ground, UN blue accents, deep navy for weight, flat
   surfaces, tight corners and a strict sans-serif hierarchy.
   ============================================================ */
:root{
  --white:#ffffff;
  --un-blue:#009EDB; --blue-deep:#0A6BA8; --blue-dark:#08405F;
  --navy:#0B2545; --navy-2:#123356; --navy-3:#1B4B73;
  --green:#0B2545; --green-l:#0A6BA8; --green-soft:#E8F4FA;
  --blue:#0A6BA8; --blue-d:#08405F;
  --gold:#E8B85B; --gold-l:#F2D49B;
  --ivory:#F4F7F9; --cream:#F7F6EF;
  --grey:#F4F7F9; --grey-2:#54646F;
  --charcoal:#1D1D1B; --text:#1D1D1B; --muted:#54646F;
  --bg:#F4F7F9; --card:#ffffff;
  --border:#DDE3E8; --radius:3px;
  --shadow:0 1px 2px rgba(11,37,69,.06);
  --shadow-lg:0 2px 4px rgba(11,37,69,.06),0 10px 24px rgba(11,37,69,.10);
  --font:"Roboto","Helvetica Neue",Helvetica,Arial,sans-serif;
  --font-display:var(--font);
}
body{background:var(--bg);color:var(--text);font-family:var(--font);font-size:16.5px;line-height:1.7}
h1,h2,h3,h4{color:var(--navy);font-family:var(--font-display);font-weight:700;letter-spacing:-.015em}
h1{font-weight:600}
section .wrap > .card, .card{background:var(--card)}
a{color:var(--blue);text-decoration:none}
a:hover{color:var(--blue-d);text-decoration:underline}

/* header */
.site{background:#fff;border-bottom:1px solid var(--border)}
.brand b{color:var(--green)}
.brand small{color:var(--grey-2);letter-spacing:.16em}
nav.main a{color:#3b3b3b;border-radius:3px}
nav.main a:hover{background:var(--green-soft);color:var(--green);text-decoration:none}
nav.main a[aria-current="page"]{color:var(--green);font-weight:600;background:transparent;box-shadow:inset 0 -2px 0 var(--green)}

/* buttons: flat, square-ish, one action colour */
.btn{border-radius:4px;background:var(--green);color:#fff;font-weight:600;box-shadow:none;border:1px solid transparent}
.btn:hover{background:var(--green-l);color:#fff;transform:none;box-shadow:none;text-decoration:none}
.btn.gold{background:var(--blue);color:#fff;border-color:var(--blue)}
.btn.gold:hover{background:var(--blue-d);color:#fff;border-color:var(--blue-d)}
.btn.ghost{background:#fff;color:var(--green);border-color:#c9d3cd}
.btn.ghost:hover{background:var(--green-soft);border-color:var(--green);color:var(--green)}
.btn.on-dark{background:transparent;color:#fff;border-color:rgba(255,255,255,.75)}
.btn.on-dark:hover{background:#fff;color:var(--green);border-color:#fff}

/* hero: one photograph, solid scrim, restrained type */
.hero{background:var(--green);color:#fff}
.hero .shot img{opacity:1;object-position:center 42%}
.hero .veil{background:rgba(20,43,69,.68)}
.hero .inner{padding:76px 22px 64px}
.hero h1{color:#fff;font-weight:600;letter-spacing:-.02em;max-width:26ch}
.hero h1 em{color:#fff;font-style:normal}
.hero .lead{color:rgba(255,255,255,.94);max-width:58ch}
.hero-motto{font-family:var(--font);font-style:normal;font-weight:500;color:#f2d9c6;letter-spacing:.02em}
.kicker{color:#d6e7dc;letter-spacing:.16em}
.hero-actions{margin-top:26px}
.hero-facts{margin-top:44px;background:transparent;border:0;gap:1px}
.hero-facts div{background:rgba(0,0,0,.22);padding:16px 18px}
.hero-facts b{color:#fff}
.hero-facts span{color:rgba(255,255,255,.82)}

/* sections */
section.alt{background:var(--grey);border-top:1px solid #ebebeb;border-bottom:1px solid #ebebeb}
.eyebrow{color:var(--green);letter-spacing:.14em;font-weight:600}
.motto-line{font-family:var(--font-display);font-style:italic;color:var(--gold-l);font-size:19px}

/* cards + content blocks */
.card{border:1px solid var(--border);border-radius:4px;box-shadow:none;background:#fff}
.card:hover{transform:none;border-color:#cfd8d3;box-shadow:var(--shadow-lg)}
.card .ico{background:var(--green-soft);color:var(--green);border-radius:4px}
.pcard{border-radius:4px;border:1px solid var(--border);box-shadow:none}
.pcard:hover{transform:none;box-shadow:var(--shadow-lg)}
.phead{color:var(--green)}
.band{background:var(--green);border-radius:4px}
.band h2{color:var(--charcoal)}
.band p{color:var(--grey-2)}
.notice{background:var(--green-soft);border:1px solid #cfe0d6;border-left:4px solid var(--green);border-radius:4px;color:#22463a}
.notice b{color:var(--green)}
.stats{gap:1px;background:var(--border);border:1px solid var(--border);border-radius:4px}
.stat{background:#fff;border:0;border-radius:0;box-shadow:none;padding:24px}
.stat b{color:var(--green)}
.stat span{color:var(--grey-2)}
.stat .note{background:var(--grey);color:var(--grey-2);border-radius:3px}

/* photography: consistent ratios, flat framing */
.photo{border-radius:4px;box-shadow:none;border:1px solid var(--border);background:#fff}
.photo img{aspect-ratio:16/9;object-fit:cover;object-position:center 45%}
.photo.tall img{aspect-ratio:3/4;object-position:center 30%}
.photo figcaption{color:var(--grey-2);background:#fff}

/* tables, forms, misc */
.tag{background:var(--green-soft);color:var(--green);border-radius:3px}
.crumbs{color:var(--grey-2)}
.crumbs a{color:var(--grey-2)}
.wa{background:var(--green)}
.legal,.form-note{color:var(--grey-2)}
input,select,textarea{border:1px solid #cfcfcf;border-radius:4px;font-family:var(--font)}
input:focus,select:focus,textarea:focus{outline:2px solid var(--blue);outline-offset:1px;border-color:var(--blue)}
.foot-grid a{color:rgba(255,255,255,.86)}
.skip{background:var(--green)}

"""

NAV = [
    ("index.html", "Home"),
    ("about.html", "About Us"),
    ("projects.html", "Our Programmes"),
    ("impact.html", "Our Impact"),
    ("partnerships.html", "Partnerships"),
    ("transparency.html", "Transparency"),
    ("gallery.html", "Gallery"),
    ("news.html", "News"),
    ("contact.html", "Contact"),
]


def nav(current: str) -> str:
    items = []
    for href, label in NAV:
        cur = ' aria-current="page"' if href == current else ""
        items.append(f'<a href="{href}"{cur}>{label}</a>')
    items.append('<a class="donate" href="donate.html">Support Us</a>')
    return f"""<div class="utility"><div class="wrap"><span>Fort Portal · Western Uganda</span><span class="u-links"><a href="partnerships.html">Partner with us</a><a href="transparency.html">Transparency</a><a href="contact.html">Contact</a></span></div></div>
<header class="site">
  <a class="skip" href="#main">Skip to content</a>
  <div class="wrap bar">
    <a class="brand" href="index.html" aria-label="{ORG_NAME} home">
      <img class="mark" src="img/logo.webp" alt="" width="44" height="44" aria-hidden="true">
      <span><b>EasyDuke</b><small>Foundation</small></span>
    </a>
    <button class="menu-toggle" id="menu" aria-label="Open menu" aria-expanded="false" aria-controls="nav">☰</button>
    <nav class="main" id="nav" aria-label="Main navigation">
      {''.join(items)}
    </nav>
  </div>
</header>"""


def footer() -> str:
    return f"""<footer class="site">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="brand" href="index.html"><span class="mark" aria-hidden="true"></span>
          <span><b>EasyDuke</b><small>Foundation</small></span></a>
        <p class="motto-line">&ldquo;{MOTTO}&rdquo;</p>
        <p style="margin:0;max-width:34ch">A community development organisation in Fort Portal, Western Uganda. {TAGLINE}</p>
      </div>
      <div>
        <h4>Organisation</h4>
        <ul>
          <li><a href="about.html">About us</a></li>
          <li><a href="about.html#governance">Leadership and governance</a></li>
          <li><a href="transparency.html">Transparency</a></li>
          <li><a href="impact.html">Our impact</a></li>
          <li><a href="news.html">News and stories</a></li>
        </ul>
      </div>
      <div>
        <h4>Work with us</h4>
        <ul>
          <li><a href="partnerships.html">Partner with us</a></li>
          <li><a href="donate.html">Donate</a></li>
          <li><a href="projects.html">Our projects</a></li>
          <li><a href="contact.html">Contact</a></li>
        </ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul>
          <li><a href="tel:{TEL}">{PHONE}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li>{ADDRESS}</li>
          <li>Open 24 hours, every day</li>
          <li><a href="{MAPS}">Find us on Google Maps</a></li>
        </ul>
      </div>
    </div>
    <div class="legal">
      <span>© {YEAR} {ORG_NAME}. Fort Portal, Uganda.</span>
      <span><a href="transparency.html">Transparency</a> · <a href="contact.html">Contact</a> · <a href="donate.html">Donate</a></span>
    </div>
  </div>
</footer>
<a class="wa" href="{WHATSAPP}" aria-label="Message EasyDuke Foundation on WhatsApp">
  <span aria-hidden="true">◉</span> WhatsApp us
</a>
<script>
(function(){{
  var m=document.getElementById('menu'), n=document.getElementById('nav');
  if(m&&n){{ m.addEventListener('click', function(){{
    var open=n.classList.toggle('open');
    m.setAttribute('aria-expanded', open?'true':'false');
    m.textContent = open ? '✕' : '☰';
  }}); }}
  // close the menu after choosing a link on small screens
  if(n){{ n.addEventListener('click', function(e){{
    if(e.target.tagName==='A' && window.innerWidth<=780){{ n.classList.remove('open');
      m.setAttribute('aria-expanded','false'); m.textContent='☰'; }}
  }}); }}
  // reveal on scroll
  var els=document.querySelectorAll('.reveal');
  if('IntersectionObserver' in window){{
    var io=new IntersectionObserver(function(entries){{
      entries.forEach(function(en){{ if(en.isIntersecting){{ en.target.classList.add('in'); io.unobserve(en.target); }} }});
    }}, {{rootMargin:'0px 0px -60px 0px'}});
    els.forEach(function(el){{ io.observe(el); }});
  }} else {{ els.forEach(function(el){{ el.classList.add('in'); }}); }}
}})();
</script>"""


def seo_desc(d):
    """Keep descriptions inside the length Google shows without cutting mid-word."""
    d = " ".join(d.split())
    if len(d) <= 158:
        return d
    parts = re.split(r"(?<=[.!?])\s+", d)
    out = ""
    for s in parts:
        cand = (out + " " + s).strip()
        if len(cand) <= 158:
            out = cand
        else:
            break
    if len(out) >= 110:
        return out
    cut = d[:155].rsplit(" ", 1)[0].rstrip(" ,;:—-")
    return cut + "."


def breadcrumb(path, title):
    """BreadcrumbList so Google can show the trail instead of a bare URL."""
    items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"}]
    if path != "index.html":
        items.append({"@type": "ListItem", "position": 2, "name": title.split("|")[0].strip(), "item": BASE + "/" + path})
    return json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}, ensure_ascii=False)


def page(path, title, desc, body, current, schema="", body_class=""):
    schema_block = f'<script type="application/ld+json">{schema}</script>' if schema else ""
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{seo_desc(desc)}">
<link rel="canonical" href="{BASE}/{path}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
<meta name="theme-color" content="#0b2233">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{ORG_NAME}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{seo_desc(desc)}">
<meta property="og:url" content="{BASE}/{path}">
<meta property="og:image" content="{BASE}/img/outreach.webp">
<link rel="icon" type="image/png" sizes="32x32" href="img/favicon-32.png">
<link rel="apple-touch-icon" sizes="180x180" href="img/apple-touch-icon.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{seo_desc(desc)}">
<meta name="twitter:image" content="{BASE}/img/outreach.webp">
<link rel="stylesheet" href="styles.css?v=2026-12-18">
{schema_block}
<script type="application/ld+json">{breadcrumb(path, title)}</script>
</head>
<body{body_class}>
{nav(current)}
<main id="main">
{body}
</main>
{footer()}
{HERO_JS}
</body>
</html>
"""
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(doc)
    return path


def org_schema():
    return json.dumps({
        "@context": "https://schema.org",
        "@type": "NGO",
        "name": ORG_NAME,
        "slogan": MOTTO,
        "url": BASE + "/",
        "description": "A community development organisation in Fort Portal, Western Uganda, working across education, conservation, youth empowerment, community welfare and sustainable livelihoods.",
        "email": EMAIL,
        "telephone": TEL,
        "address": {"@type": "PostalAddress", "streetAddress": "Fort Portal–Kamwenge Road",
                    "addressLocality": "Fort Portal", "addressRegion": "Western Region", "addressCountry": "UG"},
        "areaServed": {"@type": "Place", "name": "Fort Portal and Kabarole District, Uganda"},
        "openingHours": "Mo-Su 00:00-23:59",
        "hasMap": MAPS,
        "logo": BASE + "/img/logo-512.png",
        "image": BASE + "/img/logo-512.png",
    }, ensure_ascii=False)


def crumbs(label):
    return f'<div class="crumbs"><a href="index.html">Home</a> › {label}</div>'


def phead(kicker, h1, lead, crumb=None):
    c = f'<div class="crumbs"><a href="index.html">Home</a> › {crumb}</div>' if crumb else ""
    return f"""<section class="phead"><div class="wrap">
  {c}
  <div class="kicker">{kicker}</div>
  <h1>{h1}</h1>
  <p class="lead">{lead}</p>
</div></section>"""


# ─────────────────────────────────────────────────────────── project content
PROJECTS = [
    {
        "slug": "special-hire", "num": "01", "title": "Special Hire & Safaris",
        "tag": "Economic empowerment", "img": "vehicle.webp",
        "images": [("vehicle.webp", "One of the vehicles available for hire, with a driver."),
                   ("safari-vehicle.webp", "A guest with the driver beside the safari vehicle before a trip."),
                   ("vehicle-2.webp", "The same vehicle from the side."),
                   ("elephants-1.webp", "Elephants at the water's edge, seen from the boat on the Kazinga Channel."),
                   ("elephants-2.webp", "A family group of elephants on the bank."),
                   ("warthogs.webp", "Warthogs grazing among candelabra euphorbia in Queen Elizabeth National Park."),
                   ("crocodile.webp", "A crocodile resting on the channel bank."),
                   ("kyambura-lookout.webp", "A guest and guide at the Kyambura Gorge viewpoint."),
                   ("boat-cruise.webp", "A guest on the launch cruise along the channel.")],
        "summary": "Vehicle hire and guided safaris that employ local drivers and fund the foundation's community work.",
        "intro": "Special hire is the commercial engine of EasyDuke Foundation. Visitors hire a vehicle with a driver for safaris, airport transfers and daily travel around Fort Portal. The income pays local wages and carries the programmes that do not earn money.",
        "problem": "Work in the tourism belt around Fort Portal is seasonal and often captured by operators based in Kampala. Drivers and guides who live here see little of the money that passes through, and a community organisation without an income of its own depends entirely on donors.",
        "objectives": ["Employ local drivers and guides on fair terms.",
                       "Provide reliable, insured vehicles for visitors and local clients.",
                       "Keep tourism spending circulating in the Fort Portal area.",
                       "Use trading income to support education and community programmes."],
        "beneficiaries": "Local drivers and guides, their households, and the community programmes funded by the surplus.",
        "activities": ["Vehicle hire with driver for safaris and transfers.",
                       "Guided trips to Kibale, Queen Elizabeth and the crater lakes.",
                       "Airport transfers and long-distance journeys.",
                       "Vehicle maintenance and driver scheduling."],
        "outcomes": ["Paid work for local drivers and guides.",
                     "A dependable service that repeat visitors can book directly.",
                     "A predictable income line that community programmes can plan around."],
        "approach": "Bookings are taken by phone or WhatsApp and confirmed directly with the client. Drivers are from the local area. The service is run as a trading activity of the foundation, not a separate company, so the surplus is visible and can be directed to programmes.",
        "funding": ["A second vehicle to meet demand in peak season.",
                    "Driver training and defensive driving refreshers.",
                    "Insurance, servicing and safety equipment."],
        "partnership": "Tour operators and lodges who want a reliable local transport partner; travel agents booking Western Uganda itineraries.",
    },
    {
        "slug": "swamp-walk", "num": "02", "title": "Karamaga Swamp Walk",
        "tag": "Conservation", "img": "wetland-karamaga.webp",
        "images": [("wetland-karamaga.webp", "The Karamaga wetland: papyrus and tall grass with wild palms and taro, under open sky."),
                   ("escarpment-view.webp", "A guide and a guest at a lookout above green wetland and forest."),
                   ("salt-pans.webp", "A guest and a local guide walking across the salt pans.")],
        "summary": "Guided walks and bird watching that give a wetland a paying value, so it stays standing.",
        "intro": "The Karamaga swamp sits beside the Fort Portal–Kamwenge road. Local guides take visitors into it on foot, explaining what lives there and why the wetland matters. Entry fees pay the guides, which turns conservation into something the community earns from.",
        "problem": "Wetlands in Western Uganda are drained and filled because they appear to have no economic value to the people living beside them. Conservation that forbids use rarely lasts; conservation that pays is more likely to.",
        "objectives": ["Protect the wetland and the birds and monkeys that depend on it.",
                       "Train and pay local guides.",
                       "Teach visitors and school groups about the ecosystem.",
                       "Create an income stream tied to keeping the swamp intact."],
        "beneficiaries": "Local guides, school groups, visiting birders and the households around the wetland.",
        "activities": ["Guided swamp walks, typically with bird and monkey watching.",
                       "Bird watching for visiting enthusiasts.",
                       "Environmental education visits for schools.",
                       "Bee keeping on the margins, as listed on the foundation's own signage."],
        "outcomes": ["A wetland with a demonstrated local value.",
                     "Guides earning from conservation rather than from draining it.",
                     "Awareness among visitors and schoolchildren."],
        "approach": "Walks are led by local guides who know the routes and the species. Groups are kept small. The site is walked on foot only, with no clearing or construction in the wetland.",
        "funding": ["Guide training and identification materials.",
                    "A simple visitor shelter and interpretation boards.",
                    "Binoculars for loan to school groups."],
        "partnership": "Birding societies, tour operators, schools and conservation organisations interested in community-managed wetlands.",
    },
    {
        "slug": "camping", "num": "03", "title": "Camping & Outdoor Gear",
        "tag": "Youth empowerment", "img": "nursery-grounds.webp",
        "images": [("nursery-grounds.webp", "The foundation's grounds: open lawn on the hillside, shaded raised beds and young trees in grow bags."),
                   ("grounds.webp", "The open ground on the site where camping groups pitch tents.")],
        "summary": "Camping equipment and outdoor services that let young people earn from tourism they can run themselves.",
        "intro": "Travellers heading further west often arrive without gear. The foundation provides tents, sleeping equipment and camp supplies, and trains young people to run campsite services. It is a low-capital entry point into tourism for people who would otherwise only find casual labour.",
        "problem": "Young people in the area have few routes into tourism beyond occasional casual work. Equipment costs keep them out of the parts of the trade that can be run as a small business.",
        "objectives": ["Provide camping equipment for hire and sale.",
                       "Train young people in campsite management and customer care.",
                       "Create small business opportunities in outdoor tourism.",
                       "Support visitors travelling on a modest budget."],
        "beneficiaries": "Young people entering tourism work, and budget travellers visiting the area.",
        "activities": ["Tent and sleeping equipment hire.",
                       "Camp supplies and basic outdoor gear.",
                       "Campsite operations and upkeep.",
                       "Practical training for young people on the team."],
        "outcomes": ["Young people with a trade they can repeat.",
                     "Visitors able to stay longer and spend locally.",
                     "Equipment that earns rather than sitting idle."],
        "approach": "Gear is kept on site and hired or sold to visitors. Training happens on the job, with the experienced team supervising. The site is open 24 hours, which suits late arrivals.",
        "funding": ["Additional tents and sleeping equipment.",
                    "Campsite sanitation and shelter improvements.",
                    "A structured training programme for new staff."],
        "partnership": "Outdoor and travel businesses, gear manufacturers able to donate or discount equipment, and youth employment programmes.",
    },
    {
        "slug": "education", "num": "04", "title": "Education Support",
        "tag": "Education", "img": "class-1.webp",
        "images": [("class-1.webp", "Children at wooden benches in the classroom, heads down over their exercise books, a teacher working at the front."),
                   ("class-2.webp", "A younger group with their teacher in the same classroom, sharing a table."),
                   ("class-3.webp", "The classroom filling up, with pupils at desks across the room.")],
        "summary": "School support for vulnerable children: materials, fees where needed, retention and mentoring.",
        "intro": "The classroom on the foundation site serves children from the surrounding community. Support covers the things that most often end a child's schooling: exercise books, pens, uniforms, shoes and fees. The aim is unglamorous and specific: keep children in school.",
        "problem": "Families around Fort Portal face school costs that arrive all at once. When money is short, the first things cut are books, uniforms and fees, and the child who drops out rarely returns.",
        "objectives": ["Keep vulnerable children enrolled and attending.",
                       "Provide scholastic materials and uniforms.",
                       "Cover fees where a family genuinely cannot.",
                       "Mentor children and follow their progress."],
        "beneficiaries": "Children from the surrounding community who are at risk of dropping out, prioritised by need.",
        "activities": ["Distribution of exercise books, pens and uniforms.",
                       "Payment of school fees for the most vulnerable cases.",
                       "Mentoring and follow-up with families and schools.",
                       "Classroom teaching and study support on site."],
        "outcomes": ["Children retained in school through the year.",
                     "Families relieved of costs they cannot meet.",
                     "A record of each supported child's attendance and progress."],
        "approach": "Need is assessed with the family and the school. Support is provided in kind wherever possible, because materials reach the child directly. Children are not photographed for publicity without the family's agreement, and names are not published.",
        "funding": ["Termly scholastic materials for the children on the programme.",
                    "Uniforms and shoes.",
                    "Fees for the most vulnerable cases.",
                    "Mentoring and follow-up time."],
        "partnership": "Schools, education charities, child sponsorship programmes and individual sponsors.",
    },
    {
        "slug": "outreach", "num": "05", "title": "Community Outreach — Healing Wings",
        "tag": "Community welfare", "img": "outreach.webp",
        "images": [("outreach.webp", "A community outreach day with volunteers and neighbours at tables under a tent."),
                   ("roadside-sign.webp", "The foundation's roadside sign on the Karamaga road, listing the swamp walk, camping, hire and the Healing Wings services."),
                   ("meeting.webp", "A community meeting in the hall."),
                   ("talk.webp", "A talk to the team in the hall."),
                   ("gathering.webp", "Neighbours gathered under a tent."),
                   ("community-visit.webp", "A home visit in the banana plots, with neighbours gathered."),
                   ("community-talk.webp", "A speaker addressing seated residents outdoors."),
                   ("ceremony-register.webp", "Signing the attendance register at a community event."),
                   ("ceremony-signing.webp", "Registering at the event table."),
                   ("team-meeting.webp", "A team meeting indoors.")],
        "summary": "Community welfare and mobilisation from the hall at Healing Wings, on the same site.",
        "intro": "Healing Wings is the church hall on the foundation site, and it is where community work happens: gatherings, welfare support for vulnerable households, awareness sessions and volunteer activity. The building serves travellers, the team and the neighbourhood.",
        "problem": "Vulnerable households in the area, particularly elderly people and families affected by illness or loss, fall outside formal support. Information about health, child protection and money matters often does not reach them.",
        "objectives": ["Support vulnerable households with practical help.",
                       "Mobilise the community for shared action.",
                       "Share practical awareness on health, protection and livelihoods.",
                       "Give volunteers a structured way to take part."],
        "beneficiaries": "Vulnerable households and neighbours around the site, and volunteers from the community.",
        "activities": ["Community gatherings and meetings in the hall.",
                       "Welfare support for households in difficulty.",
                       "Awareness sessions and talks.",
                       "Organised volunteer days."],
        "outcomes": ["Households that are not left alone in a crisis.",
                     "A community that can be convened quickly when needed.",
                     "Volunteers with a defined role."],
        "approach": "Work is led from the hall, with the church and the foundation sharing the same site and the same people. Support is practical and decided with the household, not for it.",
        "funding": ["Basic household support for emergency cases.",
                    "Hall upkeep and equipment.",
                    "Volunteer coordination and transport."],
        "partnership": "Churches, local government community services, health outreach teams and volunteer networks.",
    },
    {
        "slug": "farming", "num": "06", "title": "Farming & Sustainable Livelihoods",
        "tag": "Livelihoods", "img": "coffee.webp",
        "images": [("coffee.webp", "A field visit at a coffee plot."),
                   ("banana.webp", "Bananas and cassava growing on the same plot."),
                   ("avocado.webp", "Avocado trees in fruit."),
                   ("orchard.webp", "The avocado orchard on the grounds."),
                   ("farm-visit.webp", "A visit to a homestead garden with papaya and banana.")],
        "summary": "Coffee, bananas, cassava, avocados and bee keeping, with farmer training and food security.",
        "intro": "The land around the site grows coffee, bananas, cassava and avocados, and the foundation's own signage lists bee keeping alongside the walks. This programme works with farmers on the practical side: better planting, better handling after harvest, and a fairer share of the price.",
        "problem": "Smallholders in the area carry the risk of a bad season and the loss of value after harvest. Coffee and fruit are often sold unprocessed at the farm gate, and training rarely reaches the plots that need it.",
        "objectives": ["Improve yields and post-harvest handling on existing plots.",
                       "Diversify household income across several crops.",
                       "Support food security at household level.",
                       "Train farmers in practical, low-cost methods."],
        "beneficiaries": "Smallholder farmers and their households around Fort Portal and Kamwenge Road.",
        "activities": ["Farmer training and field days on real plots.",
                       "Coffee, banana, cassava and avocado production support.",
                       "Bee keeping.",
                       "Post-harvest handling and collective selling where possible."],
        "outcomes": ["Better handling and less loss after harvest.",
                     "Households with more than one income source.",
                     "Farmers able to negotiate from a stronger position."],
        "approach": "Training happens on working plots, not in a classroom. Farmers see a method on a neighbouring farm before trying it. The foundation's own land is used as a demonstration site.",
        "funding": ["Seedlings and planting material.",
                    "Training days and demonstration plots.",
                    "Bee hives and protective equipment.",
                    "Simple post-harvest equipment."],
        "partnership": "Coffee cooperatives and exporters, agricultural extension services, agro-input suppliers and food security programmes.",
    },
]


def pcard(p):
    return f"""<a class="pcard reveal" href="project-{p['slug']}.html">
  <div class="thumb"><img src="img/{p['img']}" alt="{p['images'][0][1]}" loading="lazy" decoding="async" width="960" height="432"></div>
  <div class="body">
    <span class="tag">{p['tag']}</span>
    <h3>{p['num']}. {p['title']}</h3>
    <p>{p['summary']}</p>
    <span class="more">Read the project →</span>
  </div>
</a>"""


def tick_list(items, cls=""):
    return '<ul class="ticks %s">%s</ul>' % (cls, "".join(f"<li>{i}</li>" for i in items))


def build_home():
    hero = f"""<section class="hero">
  <div class="shot slides" id="hero-slides">
    <img class="slide on" src="img/outreach.webp" alt="Neighbours and volunteers gathered under a tent on a community outreach day" width="960" height="432" fetchpriority="high" decoding="async">
    <img class="slide" src="img/class-1.webp" alt="Children at wooden benches in the classroom, heads down over their exercise books" width="960" height="432" loading="lazy" decoding="async">
    <img class="slide" src="img/coffee.webp" alt="A coffee plot on a smallholder farm, with healthy green bushes" width="960" height="432" loading="lazy" decoding="async">
    <img class="slide" src="img/escarpment-view.webp" alt="A guide and a guest at a lookout above green wetland and forest" width="960" height="432" loading="lazy" decoding="async">
    <div class="slide-dots" aria-label="Hero photographs">
      <button class="dot on" type="button" aria-label="Show the community outreach photograph" data-i="0"></button>
      <button class="dot" type="button" aria-label="Show the classroom photograph" data-i="1"></button>
      <button class="dot" type="button" aria-label="Show the coffee farm photograph" data-i="2"></button>
      <button class="dot" type="button" aria-label="Show the wetland lookout photograph" data-i="3"></button>
    </div>
  </div>
  <div class="veil"></div>
  <div class="inner">
    <div class="kicker">Fort Portal · Western Uganda</div>
    <p class="hero-motto">&ldquo;{MOTTO}&rdquo;</p>
    <h1>Building Better Communities. <em>Creating Sustainable Opportunities.</em></h1>
    <p class="lead">EasyDuke Foundation is a community development organisation working on education, conservation, youth empowerment, community welfare and sustainable livelihoods in Western Uganda. Our trading activities pay for our community work.</p>
    <div class="hero-actions">
      <a class="btn gold" href="donate.html">Donate</a>
      <a class="btn on-dark" href="partnerships.html">Partner With Us</a>
      <a class="btn on-dark" href="projects.html">Explore Our Work</a>
    </div>
    <div class="hero-facts">
      <div><b>6</b><span>development programmes</span></div>
      <div><b>Fort Portal</b><span>Kabarole, Western Uganda</span></div>
      <div><b>24 hours</b><span>open every day</span></div>
      <div><b>4.6 / 5</b><span>Google rating, 127 reviews</span></div>
    </div>
  </div>
</section>"""

    mission = f"""<section><div class="wrap"><div class="split">
  <div>
    <div class="eyebrow">Who we are</div>
    <h2>A local organisation, run by the people it serves</h2>
    <p class="lead">EasyDuke Foundation began as work that was already happening on the Fort Portal–Kamwenge Road: hiring out vehicles, guiding visitors into the Karamaga swamp, and supporting children who needed to stay in school.</p>
    <p>We formalised it as a foundation because the pieces belonged together. The same team runs the vehicle hire, the swamp walk and the classroom. Income from visitors pays local wages and carries the programmes that do not earn money, which keeps the organisation close to the ground instead of dependent on an office far away.</p>
    <p class="muted">We publish figures only when we can stand behind them. Where something is not yet confirmed, this website says so rather than guessing.</p>
    <a class="btn ghost" href="about.html">About the foundation</a>
  </div>
  <figure class="photo"><img src="img/team.webp" alt="Members of the EasyDuke Foundation team seated in the hall on site" loading="lazy" width="960" height="432">
    <figcaption>Part of the team at the Fort Portal site.</figcaption></figure>
</div></div></section>"""

    programmes = f"""<section class="alt"><div class="wrap">
  <div class="eyebrow">Our six development programmes</div>
  <h2>What we do</h2>
  <p class="narrow">Six programmes, one organisation. Each has its own objectives, beneficiaries and funding needs, and each is described in full.</p>
  <div class="grid g3" style="margin-top:28px">
    {''.join(pcard(p) for p in PROJECTS)}
  </div>
</div></section>"""

    impact = f"""<section><div class="wrap">
  <div class="eyebrow">Our impact</div>
  <h2>What we measure, and what we do not yet claim</h2>
  <p class="narrow">We track children supported, farmers reached, young people trained, households reached, conservation activities and jobs created. The dashboard shows a figure only once it has been verified from our own records.</p>
  <div class="stats" style="margin-top:26px">
    <div class="stat"><b class="pending">Awaiting verification</b><span>Children supported in education</span><span class="note">Baseline being confirmed</span></div>
    <div class="stat"><b class="pending">Awaiting verification</b><span>Farmers reached with training</span><span class="note">Baseline being confirmed</span></div>
    <div class="stat"><b class="pending">Awaiting verification</b><span>Young people trained</span><span class="note">Baseline being confirmed</span></div>
  </div>
  <p class="muted" style="margin-top:18px">We would rather show nothing than a number we cannot defend. Donors and partners can ask for the underlying records.</p>
  <a class="btn ghost" href="impact.html">See the full impact dashboard</a>
</div></section>"""

    tourism = f"""<section class="alt"><div class="wrap"><div class="split">
  <figure class="photo"><img src="img/safari-vehicle.webp" alt="A visitor with an EasyDuke guide beside one of the foundation vehicles" loading="lazy" width="960" height="432">
    <figcaption>A vehicle and driver hired to visitors, one of the ways the community work is paid for.</figcaption></figure>
  <div>
    <div class="eyebrow">Tourism and community development</div>
    <h2>Visitors pay for the work visitors never see</h2>
    <p class="lead">EasyDuke runs tourism and trade on the same compound as its community programmes. Visitors hire a vehicle with a driver, walk the Karamaga swamp with a local guide, or camp on the site.</p>
    <p>That income is not a side business. It pays the wages of the drivers and guides who live here, and the surplus carries the programmes that cannot earn: the classroom, the outreach days and the school support.</p>
    <ul class="ticks">
      <li>Guiding and driving fees stay with local people, not an operator based in Kampala.</li>
      <li>Commercial income means a drop in donations does not close the classroom.</li>
      <li>Visitors see the programmes for themselves while they are on site.</li>
    </ul>
    <div style="display:flex;gap:10px;flex-wrap:wrap">
      <a class="btn" href="project-special-hire.html">Tour and travel services</a>
      <a class="btn ghost" href="project-swamp-walk.html">The swamp walk</a>
    </div>
  </div>
</div></div></section>"""

    farming = f"""<section><div class="wrap"><div class="split">
  <div>
    <div class="eyebrow">Farming and sustainable livelihoods</div>
    <h2>Training on working plots, not in a classroom</h2>
    <p class="lead">Farmers learn on land that is actually being farmed. The foundation own ground is used as a demonstration site, and a farmer sees a method working on a neighbouring plot before trying it at home.</p>
    <p>The work covers coffee, bananas, cassava and avocado, with beehives and simple post-harvest equipment alongside. The aim is that a farmer can negotiate from a stronger position when it is time to sell.</p>
    <a class="btn ghost" href="project-farming.html">Read the farming programme</a>
  </div>
  <figure class="photo"><img src="img/coffee.webp" alt="A field visit at a coffee plot with farmers and visitors among the trees" loading="lazy" width="960" height="432">
    <figcaption>A field visit at a coffee plot near Fort Portal.</figcaption></figure>
</div></div></section>"""

    why = f"""<section class="dark"><div class="wrap">
  <div class="eyebrow">Why partner with EasyDuke Foundation</div>
  <h2>Local knowledge, low overheads, visible work</h2>
  <div class="grid g4" style="margin-top:26px">
    <div class="card" style="background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.14)">
      <div class="ico" style="background:rgba(232,117,53,.20);color:var(--gold-l)">◎</div>
      <h3>We are the community</h3><p>Our team lives here. The people running the programmes are the people the programmes serve.</p></div>
    <div class="card" style="background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.14)">
      <div class="ico" style="background:rgba(232,117,53,.20);color:var(--gold-l)">↺</div>
      <h3>Trading income first</h3><p>Vehicle hire and tourism already earn. Your funding extends programmes rather than paying for everything from zero.</p></div>
    <div class="card" style="background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.14)">
      <div class="ico" style="background:rgba(232,117,53,.20);color:var(--gold-l)">✓</div>
      <h3>Honest reporting</h3><p>We say what is verified and what is not. We do not publish invented statistics to look bigger.</p></div>
    <div class="card" style="background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.14)">
      <div class="ico" style="background:rgba(232,117,53,.20);color:var(--gold-l)">⌂</div>
      <h3>One site, six programmes</h3><p>A single visit lets a partner see education, conservation, welfare and livelihoods in one place.</p></div>
  </div>
</div></section>"""

    partner = f"""<section><div class="wrap"><div class="band">
  <div class="eyebrow" style="color:var(--gold-l)">Donors and investors</div>
  <h2>Partner with EasyDuke Foundation</h2>
  <p>We work with international donors, grant-making foundations, corporate social responsibility programmes, development partners and individual sponsors. Charitable donations and grants are separate from commercial investment, and we never promise financial returns on a donation.</p>
  <div class="hero-actions">
    <a class="btn gold" href="partnerships.html">Partner with us</a>
    <a class="btn ghost" href="proposal/EasyDuke-Foundation-Project-Proposal.pdf">Download our project proposal (PDF)</a>
  </div>
</div></div></section>"""

    stories = f"""<section class="alt"><div class="wrap">
  <div class="eyebrow">Stories from the field</div>
  <h2>What the work looks like</h2>
  <p class="narrow">These are the foundation's own photographs. We do not publish invented quotations or names of children.</p>
  <div class="grid g3" style="margin-top:26px">
    <div class="story"><blockquote>A classroom that runs in a church hall, with children on wooden benches and a teacher writing at the front.</blockquote>
      <cite>Education support · <a href="project-education.html">read the project</a></cite></div>
    <div class="story"><blockquote>A field visit at a coffee plot, with farmers and visitors standing among the trees.</blockquote>
      <cite>Farming and sustainable livelihoods · <a href="project-farming.html">read the project</a></cite></div>
    <div class="story"><blockquote>An outreach day under a tent, with neighbours at tables and volunteers in light blue shirts.</blockquote>
      <cite>Community outreach · <a href="project-outreach.html">read the project</a></cite></div>
  </div>
</div></section>"""

    gallery = f"""<section><div class="wrap">
  <div class="eyebrow">Gallery</div>
  <h2>Life at the foundation</h2>
  <div class="photo-row" style="margin-top:24px">
    {''.join(f'<figure class="photo reveal"><img src="img/{n}" alt="{a}" loading="lazy" decoding="async" width="960" height="432"></figure>' for n, a in [("class-1.webp","Children in the classroom"),("vehicle.webp","A vehicle for hire"),("elephants-1.webp","Elephants on the Kazinga Channel"),("salt-pans.webp","Walking the salt pans"),("kyambura-lookout.webp","Kyambura Gorge viewpoint"),("outreach.webp","A community outreach day"),("coffee.webp","A coffee field visit"),("banana.webp","Bananas and cassava"),("avocado.webp","Avocado trees"),("meeting.webp","A community meeting"),("gathering.webp","Neighbours gathered under a tent")])}
  </div>
  <p style="margin-top:22px"><a class="btn ghost" href="gallery.html">Open the full gallery</a></p>
</div></section>"""

    news = f"""<section class="alt"><div class="wrap">
  <div class="eyebrow">Latest news and activities</div>
  <h2>From the field</h2>
  <div class="grid g3" style="margin-top:24px">
    <div class="card"><span class="tag">Education</span><h3>Classroom sessions continue</h3>
      <p class="muted">Children from the surrounding community are taught on site, alongside support with materials and uniforms.</p>
      <a href="project-education.html">Project page →</a></div>
    <div class="card"><span class="tag">Livelihoods</span><h3>Field visits at coffee plots</h3>
      <p class="muted">Farmers and visitors walking a coffee plot together, looking at what is working and what is not.</p>
      <a href="project-farming.html">Project page →</a></div>
    <div class="card"><span class="tag">Community</span><h3>Outreach days in the hall</h3>
      <p class="muted">Gatherings, meetings and practical support for households, run from Healing Wings on the same site.</p>
      <a href="project-outreach.html">Project page →</a></div>
  </div>
  <p style="margin-top:22px"><a class="btn ghost" href="news.html">All news and stories</a></p>
</div></section>"""

    cta = f"""<section><div class="wrap"><div class="band" style="text-align:center">
  <h2 style="max-width:22ch;margin-inline:auto">Help us keep six programmes running</h2>
  <p style="margin-inline:auto">Fund a project, sponsor a child's schooling, or partner with us on conservation or farming.</p>
  <div class="hero-actions" style="justify-content:center">
    <a class="btn gold" href="donate.html">Donate</a>
    <a class="btn ghost" href="contact.html">Talk to us</a>
  </div>
</div></div></section>"""

    body = hero + mission + programmes + impact + tourism + farming + why + partner + stories + gallery + news + cta
    page("index.html", f"{ORG_NAME} | Community development in Fort Portal, Uganda",
         "EasyDuke Foundation is a community development organisation in Fort Portal, Western Uganda, working on education, conservation, youth empowerment, community welfare and sustainable livelihoods across six programmes.",
         body, "index.html", schema=org_schema())


def build_about():
    body = phead("About us", "A community organisation, built from work that was already happening",
                 "EasyDuke Foundation works across education, conservation, youth empowerment, community welfare and sustainable livelihoods in Fort Portal, Western Uganda.", "About us")
    body += f"""<section><div class="wrap"><div class="split">
  <div>
    <div class="eyebrow">Our story</div>
    <h2>Started on a road, not in an office</h2>
    <p>The foundation grew out of work on the Fort Portal–Kamwenge Road: hiring vehicles to visitors, guiding people into the Karamaga swamp, and looking after children who needed help to stay in school.</p>
    <p>Those were never separate businesses in practice. The same team ran them from the same compound for the same visitors. Registering as a foundation made the connection visible and made the community side accountable to somebody.</p>
    <p>It also answers the question visitors ask: where does the money go? It goes to the people guiding you, and to the children in the classrooms next door.</p>
  </div>
  <figure class="photo"><img src="img/grounds.webp" alt="Trees and open ground on the foundation site" loading="lazy" width="960" height="432">
    <figcaption>The site on the Fort Portal–Kamwenge Road.</figcaption></figure>
</div></div></section>

<section class="alt"><div class="wrap">
  <div class="eyebrow">Mission, vision and values</div>
  <h2>What we are for</h2>
  <div class="grid g3" style="margin-top:24px">
    <div class="card"><div class="ico">◎</div><h3>Mission</h3>
      <p>To improve livelihoods in Western Uganda through education, conservation, youth empowerment and sustainable economic opportunities that local people own and run.</p></div>
    <div class="card"><div class="ico">◈</div><h3>Vision</h3>
      <p>Communities in Western Uganda where a child finishes school, a wetland stays intact because it pays, and a young person can earn a living without leaving home.</p></div>
    <div class="card"><div class="ico">✦</div><h3>Values</h3>
      <p>Local leadership. Honesty about what we know and what we do not. Conservation that pays its way. Accountability to the people we serve before anyone else.</p></div>
  </div>
</div></section>

<section><div class="wrap">
  <div class="eyebrow">How we work</div>
  <h2>Four principles</h2>
  <div class="grid g2" style="margin-top:24px">
    <div class="card"><h3>Trading income first</h3><p>Vehicle hire, the swamp walk and camping gear earn money. That income pays wages and reduces dependence on any single donor.</p></div>
    <div class="card"><h3>The community is the team</h3><p>Guides, drivers and staff come from the area. Decisions are made by people who live with the results.</p></div>
    <div class="card"><h3>Verified numbers only</h3><p>We publish a figure only when our own records support it. Where information is missing, this website says so.</p></div>
    <div class="card"><h3>Protection comes first</h3><p>Children are not named or photographed for publicity without the agreement of their families. See our <a href="transparency.html#safeguarding">safeguarding commitments</a>.</p></div>
  </div>
</div></section>

<section class="alt" id="governance"><div class="wrap">
  <div class="eyebrow">Leadership and governance</div>
  <h2>Who is accountable</h2>
  <p class="narrow">The foundation is led from Fort Portal. The leadership team runs the programmes day to day, and a governance body is responsible for policy, finance and safeguarding.</p>
  <table class="data" style="margin-top:22px">
    <thead><tr><th>Role</th><th>Responsibility</th><th>Details</th></tr></thead>
    <tbody>
      <tr><td>Founder and Director</td><td>Overall leadership; also leads Healing Wings church on site</td><td>Pastor Abel <span class="muted">(formal title to be confirmed)</span></td></tr>
      <tr><td>Programme leads</td><td>Education, conservation, camping, outreach and farming</td><td class="pending">Names to be published with consent</td></tr>
      <tr><td>Governance body</td><td>Policy, finance oversight, safeguarding</td><td class="pending">Composition to be published</td></tr>
      <tr><td>Finance</td><td>Bookkeeping, budgets and reporting</td><td class="pending">Arrangement to be confirmed</td></tr>
    </tbody>
  </table>
  <div class="notice" style="margin-top:22px"><b>Why there are gaps in this table.</b> We publish people's names and roles only with their agreement, and we do not invent a board to look established. The full governance structure, registration details and policies are being documented and will appear on the <a href="transparency.html">transparency page</a>.</div>
</div></section>

<section><div class="wrap">
  <div class="eyebrow">Where we work</div>
  <h2>Fort Portal and the Kamwenge Road</h2>
  <div class="split" style="margin-top:22px">
    <div>
      <p>The foundation is based on the Fort Portal–Kamwenge Road in Kabarole District, Western Uganda. Visitors look for the Karamaga Swamp Walk signpost, opposite Healing Wings.</p>
      <ul class="ticks">
        <li>Education support for children from the surrounding community.</li>
        <li>The Karamaga swamp, walked with local guides.</li>
        <li>Farming plots and an avocado orchard on and around the site.</li>
        <li>Vehicle hire and safaris across Western Uganda.</li>
      </ul>
      <a class="btn ghost" href="{MAPS}">Open in Google Maps</a>
    </div>
    <figure class="photo"><img src="img/class-2.webp" alt="Children and their teacher in the classroom on site" loading="lazy" width="960" height="432">
      <figcaption>The classroom on site.</figcaption></figure>
  </div>
</div></section>"""
    page("about.html", f"About us | {ORG_NAME}",
         "EasyDuke Foundation is a community development organisation in Fort Portal, Western Uganda. Our story, mission, vision, values, leadership and governance.",
         body, "about.html", schema=org_schema())


def build_projects():
    body = phead("Our projects", "Six development programmes, one organisation",
                 "Each programme has its own problem statement, objectives, beneficiaries and funding needs. Read the full page for any of them.", "Projects")
    body += f"""<section><div class="wrap">
  <div class="grid g3">{''.join(pcard(p) for p in PROJECTS)}</div>
</div></section>
<section class="alt"><div class="wrap"><div class="band">
  <h2>Fund a specific project</h2>
  <p>Donors can direct support to one programme rather than the organisation as a whole. Tell us which one and we will send the budget and reporting format for it.</p>
  <div class="hero-actions">
    <a class="btn gold" href="partnerships.html">Funding and partnership</a>
    <a class="btn on-dark" href="proposal/EasyDuke-Foundation-Project-Proposal.pdf">Download the project proposal</a>
  </div>
</div></div></section>"""
    page("projects.html", f"Our projects | {ORG_NAME}",
         "The six development programmes of EasyDuke Foundation: special hire and safaris, Karamaga Swamp Walk, camping and outdoor gear, education support, community outreach and sustainable farming.",
         body, "projects.html", schema=org_schema())


def build_project_pages():
    for p in PROJECTS:
        imgs = "".join(
            f'<figure class="photo reveal"><img src="img/{n}" alt="{a}" loading="lazy" decoding="async" width="960" height="432"><figcaption>{a}</figcaption></figure>'
            for n, a in p["images"])
        body = phead(p["tag"], f"{p['num']}. {p['title']}", p["summary"], f'<a href="projects.html">Projects</a> › {p["title"]}')
        body += f"""<section><div class="wrap"><div class="split">
  <div>
    <div class="eyebrow">Introduction</div>
    <h2>{p['title']}</h2>
    <p class="lead">{p['intro']}</p>
    <h3 style="margin-top:26px">The community problem we address</h3>
    <p>{p['problem']}</p>
    <h3>Target beneficiaries</h3>
    <p>{p['beneficiaries']}</p>
  </div>
  <figure class="photo"><img src="img/{p['img']}" alt="{p['images'][0][1]}" loading="lazy" width="960" height="432">
    <figcaption>{p['images'][0][1]}</figcaption></figure>
</div></div></section>

<section class="alt"><div class="wrap">
  <div class="grid g2">
    <div class="card"><div class="ico">◎</div><h3>Objectives</h3>{tick_list(p['objectives'])}</div>
    <div class="card"><div class="ico">↺</div><h3>Activities</h3>{tick_list(p['activities'])}</div>
    <div class="card"><div class="ico">✓</div><h3>Expected outcomes</h3>{tick_list(p['outcomes'])}</div>
    <div class="card"><div class="ico">⌂</div><h3>Implementation approach</h3><p>{p['approach']}</p></div>
  </div>
</div></section>

<section><div class="wrap">
  <div class="eyebrow">Photographs</div>
  <h2>This programme in pictures</h2>
  <div class="photo-row" style="margin-top:22px">{imgs}</div>
</div></section>

<section class="alt"><div class="wrap"><div class="grid g2">
  <div class="card"><h3>Funding requirements</h3>
    <p>Cost categories for this programme:</p>{tick_list(p['funding'], 'gold')}
    <p class="muted" style="font-size:14px">Line-item budgets with figures are supplied in the project proposal, because they change with the season and the number of beneficiaries. We do not publish numbers we cannot currently stand behind.</p>
    <a class="btn ghost small" href="proposal/EasyDuke-Foundation-Project-Proposal.pdf">Download the proposal</a></div>
  <div class="card"><h3>Partnership opportunities</h3>
    <p>{p['partnership']}</p>
    <p class="muted" style="font-size:14px">We are happy to start with a small, time-bound pilot and report against agreed indicators.</p>
    <div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:8px">
      <a class="btn small" href="mailto:{EMAIL}?subject=Enquiry%3A%20{p['title'].replace(' ','%20').replace('&','and')}">Discuss this project</a>
      <a class="btn ghost small" href="donate.html">Support this project</a>
    </div></div>
</div></div></section>

<section><div class="wrap"><div class="band">
  <h2>Support {p['title']}</h2>
  <p>Charitable donations and grants support this programme directly. Commercial investment is handled separately and never described as a donation.</p>
  <div class="hero-actions">
    <a class="btn gold" href="donate.html">Donate to this project</a>
    <a class="btn on-dark" href="contact.html">Ask a question</a>
  </div>
</div></div></section>"""
        schema = json.dumps({
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Projects", "item": BASE + "/projects.html"},
                {"@type": "ListItem", "position": 3, "name": p["title"], "item": f"{BASE}/project-{p['slug']}.html"},
            ],
        })
        page(f"project-{p['slug']}.html", f"{p['title']} | {ORG_NAME}",
             f"{p['summary']} Objectives, beneficiaries, activities, expected outcomes, funding requirements and partnership opportunities.",
             body, "projects.html", schema=schema)


def build_impact():
    body = phead("Our impact", "Only figures we can stand behind",
                 "This dashboard shows what we track and what has been verified. Indicators without a verified figure are shown as awaiting verification rather than filled with an estimate.", "Impact")
    body += """<section><div class="wrap">
  <div class="eyebrow">Impact dashboard</div>
  <h2>Programme indicators</h2>
  <p class="narrow">Figures are drawn from one file, <code>data/impact.json</code>, so they can be updated in one place and stay consistent across the site.</p>
  <div class="grid g3" style="margin-top:26px" id="dash">
    <div class="card"><b class="muted">Loading…</b></div>
  </div>
  <noscript><div class="notice" style="margin-top:20px"><b>JavaScript is off.</b> The dashboard needs JavaScript to read the figures file. You can also ask us directly for the current numbers.</div></noscript>
  <div class="notice" style="margin-top:24px"><b>Current status: no figures published yet.</b> We are confirming the baseline from our own records before publishing any number. If you are a donor or partner and need the underlying data for due diligence, write to <a href="mailto:easydukespecialhire@gmail.com">easydukespecialhire@gmail.com</a> and we will share what we have, including what is incomplete.</div>
</div></section>

<section class="alt"><div class="wrap">
  <div class="eyebrow">How we measure</div>
  <h2>Monitoring and evaluation</h2>
  <div class="grid g2" style="margin-top:24px">
    <div class="card"><h3>What we record</h3>
      <ul class="ticks"><li>Children supported, with attendance and materials issued.</li>
      <li>Farmers reached, by plot and by training session.</li>
      <li>Young people trained, and what they did afterwards.</li>
      <li>Households reached through outreach.</li>
      <li>Conservation activities, including walks and school visits.</li>
      <li>Paid work created, by role and duration.</li></ul></div>
    <div class="card"><h3>How we verify</h3>
      <ul class="ticks"><li>Records kept at the point of delivery, not reconstructed later.</li>
      <li>Figures checked against receipts, registers and attendance lists.</li>
      <li>Only verified figures appear on this page.</li>
      <li>Where a figure is an estimate, it is labelled as one or left out.</li></ul></div>
  </div>
  <table class="data" style="margin-top:24px">
    <thead><tr><th>Indicator</th><th>Definition</th><th>Status</th></tr></thead>
    <tbody>
      <tr><td>Children supported</td><td>Children receiving materials, fees or mentoring in the reporting period</td><td class="pending">Awaiting verification</td></tr>
      <tr><td>Farmers reached</td><td>Farmers attending at least one training or field day</td><td class="pending">Awaiting verification</td></tr>
      <tr><td>Young people trained</td><td>Young people completing campsite or guiding training</td><td class="pending">Awaiting verification</td></tr>
      <tr><td>Households reached</td><td>Households receiving outreach support</td><td class="pending">Awaiting verification</td></tr>
      <tr><td>Conservation activities</td><td>Guided walks, school visits and wetland activities</td><td class="pending">Awaiting verification</td></tr>
      <tr><td>Jobs created</td><td>Paid roles created by the foundation's trading activities</td><td class="pending">Awaiting verification</td></tr>
    </tbody>
  </table>
</div></section>"""
    body += """
<script>
(function(){
  var labels = [
    ['children_supported','Children supported','in education'],
    ['farmers_reached','Farmers reached','with training'],
    ['youth_trained','Young people trained','in tourism and guiding'],
    ['households_reached','Households reached','through outreach'],
    ['conservation_activities','Conservation activities','walks and school visits'],
    ['jobs_created','Jobs created','paid roles']
  ];
  fetch('data/impact.json', {cache:'no-store'}).then(function(r){ return r.json(); }).then(function(d){
    var dash = document.getElementById('dash');
    if(!dash) return;
    dash.innerHTML = labels.map(function(l){
      var v = d[l[0]];
      var shown = (v === null || v === undefined || v === '') ?
        '<b class="pending">Awaiting verification</b>' :
        '<b>' + Number(v).toLocaleString() + '</b>';
      var note = (v === null || v === undefined || v === '') ?
        '<span class="note">Not yet published</span>' :
        '<span class="note" style="background:#e8f3ed;color:#17613d">Verified ' + (d.updated || '') + '</span>';
      return '<div class="stat">' + shown + '<span>' + l[1] + ' ' + l[2] + '</span>' + note + '</div>';
    }).join('');
  }).catch(function(){
    var dash = document.getElementById('dash');
    if(dash) dash.innerHTML = '<div class="card"><b class="muted">Figures could not be loaded.</b><p style="margin:8px 0 0">Please ask us directly for the current numbers.</p></div>';
  });
})();
</script>"""
    page("impact.html", f"Our impact | {ORG_NAME}",
         "EasyDuke Foundation impact dashboard: children supported, farmers reached, young people trained, households reached, conservation activities and jobs created. Only verified figures are published.",
         body, "impact.html")


def build_partnerships():
    body = phead("Partner with EasyDuke Foundation", "Fund a project, or build something with us",
                 "We work with international donors, grant-making foundations, companies, development partners and individual sponsors. Charitable support and commercial investment are kept separate.", "Partnerships")
    body += """<section><div class="wrap">
  <div class="eyebrow">Ways to partner</div>
  <h2>Six routes in</h2>
  <div class="grid g3" style="margin-top:26px">
    <div class="card"><div class="ico">1</div><h3>International donor partnerships</h3><p>Longer-term support for one or more programmes, with agreed indicators and reporting. We are small enough to answer questions directly and specific enough to report on a single programme.</p></div>
    <div class="card"><div class="ico">2</div><h3>Grant funding</h3><p>Time-bound grants for a defined result: classroom materials for a term, guide training, hives and seedlings, or a campsite upgrade.</p></div>
    <div class="card"><div class="ico">3</div><h3>Corporate social responsibility</h3><p>Company support tied to a visible outcome, such as sponsoring a term of schooling or equipping the swamp walk with interpretation boards.</p></div>
    <div class="card"><div class="ico">4</div><h3>Development partnerships</h3><p>Working alongside NGOs, government community services, schools and cooperatives where our local presence is useful to a larger programme.</p></div>
    <div class="card"><div class="ico">5</div><h3>Individual sponsorship</h3><p>A single sponsor covering a child's materials and fees, with updates on progress and no photographs of the child published without the family's agreement.</p></div>
    <div class="card"><div class="ico">6</div><h3>Project investment</h3><p>Commercial investment in a trading activity, such as an additional vehicle or campsite capacity. This is separate from donation and is agreed in writing.</p></div>
  </div>
</div></section>

<section class="alt"><div class="wrap">
  <div class="eyebrow">Start here</div>
  <h2>Tell us what you want to support</h2>
  <p class="narrow">Each button opens an email to us with the subject already set. Nothing is charged, and no payment details are collected on this website.</p>
  <div class="grid g3" style="margin-top:24px">
    <a class="card" href="mailto:easydukespecialhire@gmail.com?subject=Fund%20a%20project"><h3>Fund a Project →</h3><p class="muted">Choose one of the six programmes and we will send its budget.</p></a>
    <a class="card" href="mailto:easydukespecialhire@gmail.com?subject=Become%20a%20development%20partner"><h3>Become a Development Partner →</h3><p class="muted">For NGOs, agencies and government partners.</p></a>
    <a class="card" href="mailto:easydukespecialhire@gmail.com?subject=Sponsor%20a%20child"><h3>Sponsor a Child →</h3><p class="muted">Materials, uniform and fees for one child, with updates.</p></a>
    <a class="card" href="mailto:easydukespecialhire@gmail.com?subject=Support%20community%20farming"><h3>Support Community Farming →</h3><p class="muted">Seedlings, hives, training days and post-harvest equipment.</p></a>
    <a class="card" href="mailto:easydukespecialhire@gmail.com?subject=Partner%20in%20conservation"><h3>Partner in Conservation →</h3><p class="muted">The Karamaga swamp walk, birding and environmental education.</p></a>
    <a class="card" href="proposal/EasyDuke-Foundation-Project-Proposal.pdf"><h3>Request Our Project Proposal →</h3><p class="muted">Download the PDF, or ask us for a version tailored to your format.</p></a>
  </div>
</div></section>

<section><div class="wrap">
  <div class="eyebrow">Clarity</div>
  <h2>Donations, grants and investment are not the same thing</h2>
  <div class="grid g2" style="margin-top:24px">
    <div class="card"><h3>Charitable donations and grants</h3>
      <ul class="ticks"><li>Given to support the mission, with no financial return.</li>
      <li>Reported against the programme they were given for.</li>
      <li>We never describe a donation as an investment or promise a return on it.</li></ul></div>
    <div class="card"><h3>Commercial investment</h3>
      <ul class="ticks"><li>Supports a trading activity such as vehicle hire or campsite capacity.</li>
      <li>Agreed in writing, separately from any donation.</li>
      <li>Carries commercial risk, and is not presented as charity.</li></ul></div>
  </div>
  <div class="notice" style="margin-top:22px"><b>What we will not do.</b> We will not issue a receipt, certificate or report that we cannot back with records, and we will not invent partners, registrations or results to appear more established than we are.</div>
</div></section>"""
    page("partnerships.html", f"Partner with us | {ORG_NAME}",
         "Partner with EasyDuke Foundation: international donor partnerships, grant funding, corporate social responsibility, development partnerships, child sponsorship and project investment in Fort Portal, Uganda.",
         body, "partnerships.html", schema=org_schema())


def build_donate():
    body = phead("Donate", "Support a programme that is already running",
                 "Donations go to programmes that exist today: a classroom with children in it, a swamp walked by local guides, plots farmed by local families.", "Donate")
    body += f"""<section><div class="wrap"><div class="split">
  <div>
    <div class="eyebrow">How to give</div>
    <h2>Talk to us before you send anything</h2>
    <p>We are deliberately not putting card payment or online checkout on this website. Until our donation channel is formally set up and published here, the safest way to give is to contact us first so that money reaches the right programme and is receipted properly.</p>
    <table class="data" style="margin-top:18px">
      <thead><tr><th>Method</th><th>Status</th></tr></thead>
      <tbody>
        <tr><td>Bank transfer (organisation account)</td><td class="pending">Details to be published once confirmed</td></tr>
        <tr><td>Mobile money</td><td class="pending">Details to be published once confirmed</td></tr>
        <tr><td>Online card payment</td><td class="pending">Not enabled yet</td></tr>
        <tr><td>In-kind materials</td><td>Available now — contact us</td></tr>
      </tbody>
    </table>
    <div class="notice" style="margin-top:20px"><b>Protect yourself.</b> Any request for money that does not come from the phone number or email address published on this site is not from us. If in doubt, call {PHONE} and check.</div>
    <div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:20px">
      <a class="btn" href="mailto:{EMAIL}?subject=Donation%20enquiry">Email about giving</a>
      <a class="btn ghost" href="{WHATSAPP}">WhatsApp {PHONE}</a>
    </div>
  </div>
  <div>
    <div class="card"><h3>What your support pays for</h3>
      <ul class="ticks">
        <li>Exercise books, pens and uniforms for children in the classroom.</li>
        <li>School fees where a family genuinely cannot meet them.</li>
        <li>Guide training and interpretation for the swamp walk.</li>
        <li>Seedlings, hives and training days for farmers.</li>
        <li>Tents and gear that young people use to earn from tourism.</li>
        <li>Practical support for vulnerable households.</li>
      </ul></div>
    <div class="card" style="margin-top:18px"><h3>In-kind support</h3>
      <p class="muted">Often more useful than money because it reaches people directly.</p>
      <ul class="ticks gold">
        <li>Exercise books, pens, chalk, reading books.</li>
        <li>School uniforms, shoes and bags.</li>
        <li>Tents, sleeping mats and torches.</li>
        <li>Binoculars for school groups.</li>
        <li>Bee hives, seedlings and hand tools.</li>
      </ul></div>
  </div>
</div></div></section>

<section class="alt"><div class="wrap">
  <div class="eyebrow">Accountability</div>
  <h2>What happens after you give</h2>
  <div class="grid g3" style="margin-top:24px">
    <div class="card"><h3>1. It is recorded</h3><p>Every donation is written down against the programme it was given for, with the date and the amount.</p></div>
    <div class="card"><h3>2. It is spent on that programme</h3><p>Restricted gifts stay restricted. If we cannot spend a gift as intended, we tell you before doing anything else with it.</p></div>
    <div class="card"><h3>3. You hear what happened</h3><p>You receive a short report on what was bought or delivered, and what changed. Ask for the underlying records and we will share them.</p></div>
  </div>
  <p style="margin-top:22px"><a class="btn ghost" href="transparency.html">Read our transparency commitments</a></p>
</div></section>"""

    body += f"""<section class="alt"><div class="wrap">
  <div class="eyebrow">Ways to give</div>
  <h2>Five ways to support the work</h2>
  <div class="grid g3" style="margin-top:24px">
    <div class="card"><span class="tag">Individual</span><h3>One-off donation</h3>
      <p class="muted">A single gift towards a named programme, such as classroom materials or a term of school fees.</p>
      <a href="contact.html">Arrange a gift</a></div>
    <div class="card"><span class="tag">Individual</span><h3>Monthly pledge</h3>
      <p class="muted">A recurring amount that lets a programme plan a term ahead instead of month to month.</p>
      <a href="contact.html">Set up a pledge</a></div>
    <div class="card"><span class="tag">Corporate</span><h3>Corporate sponsorship</h3>
      <p class="muted">A company can sponsor a specific programme, supply materials, or fund a defined activity on site.</p>
      <a href="partnerships.html">Sponsorship options</a></div>
    <div class="card"><span class="tag">Institutional</span><h3>Grants and development partnerships</h3>
      <p class="muted">We welcome grant-makers and development partners who want a local implementing organisation in Kabarole.</p>
      <a href="partnerships.html">Partnership information</a></div>
    <div class="card"><span class="tag">In-kind</span><h3>Materials and equipment</h3>
      <p class="muted">Exercise books, uniforms, seedlings, hives, tents or tools. In-kind support is available to arrange now.</p>
      <a href="contact.html">Offer materials</a></div>
    <div class="card"><span class="tag">Due diligence</span><h3>Ask us anything first</h3>
      <p class="muted">Ask for the records behind any programme before you commit. We would rather answer questions than overstate.</p>
      <a href="transparency.html">Transparency</a></div>
  </div>
  <div class="notice" style="margin-top:26px"><b>Donations are not investments.</b> A donation or grant is charitable support for community work. It is separate from the foundation commercial activities, it buys no equity, and we never promise a financial return, profit share or repayment on money given. Commercial partners who invest in the trading side, such as vehicle hire or camping, deal with us under a separate written agreement that is not a donation.</div>
</div></section>"""

    page("donate.html", f"Donate | {ORG_NAME}",
         "Support EasyDuke Foundation in Fort Portal, Uganda. How to give, what your support pays for, in-kind donations, and what happens to your money.",
         body, "donate.html")


def build_transparency():
    rows = [
        ("Organisational registration", "Legal name, registration number, date of registration, district", "Registration details are being documented and will be published here. We do not display a certificate number we cannot verify."),
        ("Leadership and governance", "Founder, programme leads, governance body, decision making", "Founder is Pastor Abel. Full leadership and governance structure to be published with consent — see <a href='about.html#governance'>About us</a>."),
        ("Annual reports", "One report per year: activities, results, lessons", "First annual report will be published after a full reporting year."),
        ("Financial reports", "Income and expenditure, by programme", "To be published once bookkeeping is formalised for a full period."),
        ("Project budgets", "Line-item budget for each of the six programmes", "Available on request in the project proposal; figures change with season and beneficiary numbers."),
        ("Funding utilisation", "How each restricted gift was spent", "Reported to each donor directly, with records available for inspection."),
        ("Monitoring and evaluation", "Indicators, data collection, verification", "See the <a href='impact.html'>impact dashboard</a> and its methodology."),
        ("Safeguarding and child protection", "Policy, reporting route, consequences", "Policy being formalised. Interim commitments below."),
        ("Anti-fraud and corruption", "Controls, reporting route, handling of allegations", "Policy being formalised. Interim commitments below."),
        ("Environmental and social responsibility", "How the work affects people and the environment", "Stated below."),
    ]
    body = phead("Transparency", "What we publish, and what we are still documenting",
                 "A credible organisation should be clear about the difference between what it can prove and what it is still putting in place. This page is that record.", "Transparency")
    body += """<section><div class="wrap">
  <div class="eyebrow">Disclosure register</div>
  <h2>Documents and status</h2>
  <table class="data" style="margin-top:20px">
    <thead><tr><th>Item</th><th>What it covers</th><th>Status</th></tr></thead>
    <tbody>""" + "".join(
        f"<tr><td><b>{t}</b></td><td class='muted'>{d}</td><td>{s}</td></tr>" for t, d, s in rows) + """</tbody>
  </table>
  <div class="notice" style="margin-top:22px"><b>Why so many placeholders.</b> EasyDuke Foundation is a young organisation. Publishing a fake certificate number or an invented annual report would be worse than publishing nothing, because a donor would rely on it. Each item above will be replaced with the real document as it is completed.</div>
</div></section>

<section class="alt" id="safeguarding"><div class="wrap">
  <div class="eyebrow">Safeguarding and child protection</div>
  <h2>Children come first, before publicity</h2>
  <div class="grid g2" style="margin-top:24px">
    <div class="card"><h3>Our commitments now</h3>
      <ul class="ticks">
        <li>No child's name is published on this website.</li>
        <li>No child is photographed for publicity without the family's agreement.</li>
        <li>Photographs used publicly are described by scene, not by identity.</li>
        <li>Staff and volunteers working with children are known to the community.</li>
        <li>Any concern about a child's safety is acted on first and documented after.</li>
      </ul></div>
    <div class="card"><h3>Still to formalise</h3>
      <ul class="ticks gold">
        <li>A written safeguarding policy with a named safeguarding lead.</li>
        <li>A signed code of conduct for staff and volunteers.</li>
        <li>A confidential reporting route with a defined response time.</li>
        <li>Reference checks before anyone works unsupervised with children.</li>
      </ul>
      <p class="muted" style="font-size:14px;margin-top:10px">Until the policy is published, raise any concern directly and it will be handled by the founder.</p></div>
  </div>
</div></section>

<section><div class="wrap">
  <div class="eyebrow">Anti-fraud and corruption</div>
  <h2>Money and trust</h2>
  <div class="grid g2" style="margin-top:24px">
    <div class="card"><h3>Controls in place</h3>
      <ul class="ticks"><li>Donations recorded against the programme they were given for.</li>
      <li>Restricted gifts kept restricted.</li>
      <li>Purchases supported by receipts.</li>
      <li>Records available to donors who ask.</li></ul></div>
    <div class="card"><h3>Being put in place</h3>
      <ul class="ticks gold"><li>Two-person approval for purchases above an agreed amount.</li>
      <li>A written conflict-of-interest declaration.</li>
      <li>A confidential route to report suspected fraud.</li>
      <li>Periodic independent review of the accounts.</li></ul></div>
  </div>
  <p style="margin-top:20px"><b>Reporting a concern:</b> write to <a href="mailto:easydukespecialhire@gmail.com">easydukespecialhire@gmail.com</a> or call <a href="tel:+256783092936">+256 783 092936</a>. Concerns are treated confidentially.</p>
</div></section>

<section class="alt"><div class="wrap">
  <div class="eyebrow">Environmental and social responsibility</div>
  <h2>Do no harm, and leave the wetland standing</h2>
  <div class="grid g3" style="margin-top:24px">
    <div class="card"><h3>Environment</h3><p>The swamp walk is on foot only. No clearing or construction in the wetland. Waste is collected on site, and the foundation's own signage lists rubbish pick-up as a service.</p></div>
    <div class="card"><h3>People</h3><p>Local people are employed first. Work with children follows the safeguarding commitments above. No one is excluded from a programme because of disability, religion or ethnicity.</p></div>
    <div class="card"><h3>Money</h3><p>Trading income is not hidden. Where a programme earns, that is stated plainly, and any surplus is directed to the community programmes.</p></div>
  </div>
</div></section>"""
    page("transparency.html", f"Transparency | {ORG_NAME}",
         "EasyDuke Foundation transparency: registration status, governance, annual and financial reports, project budgets, monitoring and evaluation, safeguarding, anti-fraud and environmental responsibility.",
         body, "transparency.html")


def build_news():
    items = [
        ("Education", "Classroom sessions on site", "class-1.webp",
         "Children from the surrounding community are taught in the classroom on the foundation site, alongside support with materials and uniforms. The room is shared with the church hall, which is why the space doubles as a gathering point."),
        ("Livelihoods", "A field visit at a coffee plot", "coffee.webp",
         "Farmers and visitors walked a coffee plot together, looking at what is working and what is not. Training happens on working land, not in a classroom."),
        ("Community", "An outreach day under a tent", "outreach.webp",
         "Neighbours gathered for an outreach day, with volunteers working from tables under a tent. These days are how households in difficulty are identified and supported."),
        ("Conservation", "The grounds and the swamp walk", "grounds.webp",
         "The walks begin on the grounds and continue into the Karamaga swamp with local guides. Entry fees pay the guides, which is the point: the wetland earns its keep."),
        ("Farming", "Bananas and cassava on the same plot", "banana.webp",
         "Mixed planting is normal here, and it is part of the food security message: several crops rather than one reduces the risk of a bad season."),
        ("Team", "Working with the team", "talk.webp",
         "Sessions with the team are how the programmes stay coordinated across six activities run from one site."),
    ]
    cards = "".join(f"""<article class="pcard reveal">
  <div class="thumb"><img src="img/{img}" alt="{title}" loading="lazy" decoding="async" width="960" height="432"></div>
  <div class="body"><span class="tag">{tag}</span><h3>{title}</h3><p>{text}</p></div>
</article>""" for tag, title, img, text in items)
    body = phead("News and stories", "From the field",
                 "Updates from the six programmes, told with our own photographs. We do not invent dates, quotations or names to make the work look busier than it is.", "News")
    body += f"""<section><div class="wrap">
  <div class="eyebrow">Recent activity</div>
  <h2>What has been happening</h2>
  <div class="notice" style="margin-top:16px"><b>About dates.</b> These are current activities rather than dated news stories. A dated news feed will run here once the reporting routine is in place, so that every item can carry a real date and a named author.</div>
  <div class="grid g3" style="margin-top:26px">{cards}</div>
</div></section>
<section class="alt"><div class="wrap"><div class="band">
  <h2>Want updates as they happen?</h2>
  <p>Ask us to add you to the update list, or follow the work through a partnership.</p>
  <div class="hero-actions"><a class="btn gold" href="mailto:easydukespecialhire@gmail.com?subject=Add%20me%20to%20updates">Request updates</a>
  <a class="btn on-dark" href="contact.html">Contact us</a></div>
</div></div></section>"""
    page("news.html", f"News and stories | {ORG_NAME}",
         "News and field updates from EasyDuke Foundation's six programmes in Fort Portal, Uganda: education, conservation, camping, outreach, farming and special hire.",
         body, "news.html")


GALLERY = [
    ("class-1.webp", "Children seated on wooden benches in the classroom, with a teacher writing at a desk", "Classroom on site"),
    ("class-2.webp", "Young children and their teacher in the classroom", "A lesson in progress"),
    ("class-3.webp", "Children at desks in the classroom", "Desks and children"),
    ("team.webp", "Members of the foundation team seated in the hall", "Part of the team"),
    ("vehicle.webp", "A white Toyota RAV4 with bull bar, ready for hire", "A vehicle for hire"),
    ("vehicle-2.webp", "The same vehicle seen from the side", "The vehicle from the side"),
    ("vehicle-rear.webp", "The back window of the vehicle, painted with the foundation's services", "The advert on the back window"),
    ("grounds.webp", "Trees and open ground on the site", "The grounds"),
    ("outreach.webp", "A community outreach day with tables under a tent", "Outreach day"),
    ("gathering.webp", "Neighbours gathered under a white tent", "Community gathering"),
    ("meeting.webp", "A community meeting in the hall", "Community meeting"),
    ("talk.webp", "A talk to the team in the hall", "A talk to the team"),
    ("banana.webp", "Banana plants and cassava growing together", "Bananas and cassava"),
    ("coffee.webp", "A group at a coffee plot on a field visit", "Coffee field visit"),
    ("avocado.webp", "Avocado trees in fruit", "Avocado trees"),
    ("orchard.webp", "A man standing among avocado trees", "The orchard"),
    ("safari-vehicle.webp", "A guest and the driver beside the safari vehicle", "Ready for a safari"),
    ("elephants-1.webp", "Elephants at the water's edge seen from the boat", "Elephants on the Kazinga Channel"),
    ("elephants-2.webp", "A family group of elephants on the channel bank", "Elephant family"),
    ("warthogs.webp", "Warthogs grazing among candelabra euphorbia trees", "Warthogs in the park"),
    ("crocodile.webp", "A crocodile resting on the channel bank", "Crocodile on the bank"),
    ("boat-cruise.webp", "A guest in a life jacket on the launch cruise", "On the launch cruise"),
    ("kyambura-lookout.webp", "A guest and guide at the Kyambura Gorge viewpoint", "Kyambura Gorge viewpoint"),
    ("kyambura-gorge.webp", "Forested Kyambura Gorge seen from above", "Kyambura Gorge"),
    ("wetland-karamaga.webp", "Karamaga wetland with papyrus, wild palms and taro under open sky", "Karamaga wetland"),
    ("nursery-grounds.webp", "The foundation grounds with shaded raised beds and young trees in grow bags", "Foundation grounds"),
    ("roadside-sign.webp", "The foundation's roadside sign on the Karamaga road", "Roadside sign"),
    ("salt-pans.webp", "A guest and a local guide on the salt pans", "Walking the salt pans"),
    ("escarpment-view.webp", "A guest and guide at the escarpment lookout", "The escarpment lookout"),
    ("community-visit.webp", "Neighbours gathered in the banana plots during a visit", "A community visit"),
    ("community-talk.webp", "A speaker addressing seated residents outdoors", "Speaking to residents"),
    ("farm-visit.webp", "Visitors at a homestead garden with papaya and banana", "A homestead garden visit"),
    ("ceremony-register.webp", "Signing the attendance register at a community event", "Event register"),
    ("ceremony-signing.webp", "Two attendees at the registration table", "Registration table"),
    ("team-meeting.webp", "A team meeting held indoors", "A team meeting"),
    ("culture-dress.webp", "Two men in traditional white robes with orange and patterned wraps", "Traditional dress"),
]


TALL = {"culture-dress.webp"}


def build_gallery():
    tiles = "".join(
        f'<button class="photo{" tall" if n in TALL else ""}" type="button" data-full="img/{n}" data-cap="{c}" '
        f'style="padding:0;cursor:zoom-in;text-align:left">'
        f'<img src="img/{n}" alt="{a}" loading="lazy" decoding="async" width="{720 if n in TALL else 960}" height="{960 if n in TALL else 432}">'
        f'<figcaption>{c}</figcaption></button>' for n, a, c in GALLERY)
    body = phead("Gallery", "The foundation's own photographs",
                 "Thirty-three photographs of the classroom, the team, the vehicles, the safaris, the outreach days and the land. No stock images.", "Gallery")
    body += f"""<section><div class="wrap">
  <div class="photo-row">{tiles}</div>
  <p class="muted" style="margin-top:20px">Photographs of children are described by scene. No child is named, and no photograph is used publicly without the family's agreement.</p>
</div></section>"""
    body += """
<div id="lb" role="dialog" aria-modal="true" aria-label="Photo viewer">
  <button id="x" aria-label="Close">×</button>
  <button id="p" aria-label="Previous">‹</button>
  <img id="lbi" src="img/class-1.webp" alt="Selected photograph">
  <button id="n" aria-label="Next">›</button>
</div>
<script>
(function(){
  var tiles = Array.prototype.slice.call(document.querySelectorAll('[data-full]'));
  var lb = document.getElementById('lb'), img = document.getElementById('lbi');
  var idx = 0, cur = [];
  function show(i){ idx = (i + cur.length) % cur.length; img.src = cur[idx].getAttribute('data-full'); img.alt = cur[idx].getAttribute('data-cap') || ''; }
  function openAt(i){ cur = tiles; show(i); lb.classList.add('on'); document.body.style.overflow='hidden'; }
  function close(){ lb.classList.remove('on'); document.body.style.overflow=''; }
  tiles.forEach(function(t, i){ t.addEventListener('click', function(){ openAt(i); }); });
  document.getElementById('x').addEventListener('click', close);
  document.getElementById('p').addEventListener('click', function(e){ e.stopPropagation(); show(idx-1); });
  document.getElementById('n').addEventListener('click', function(e){ e.stopPropagation(); show(idx+1); });
  lb.addEventListener('click', function(e){ if(e.target === lb) close(); });
  document.addEventListener('keydown', function(e){
    if(!lb.classList.contains('on')) return;
    if(e.key === 'Escape') close();
    if(e.key === 'ArrowLeft') show(idx-1);
    if(e.key === 'ArrowRight') show(idx+1);
  });
})();
</script>"""
    page("gallery.html", f"Gallery | {ORG_NAME}",
         "Photographs of EasyDuke Foundation's work in Fort Portal, Uganda: the classroom, the team, vehicles for hire, community outreach days, coffee and avocado plots.",
         body, "gallery.html")


def build_contact():
    body = phead("Contact us", "One number reaches everything",
                 "Vehicles, safaris, the swamp walk, camping gear, the education programme or a partnership: you reach the same team.", "Contact")
    body += f"""<section><div class="wrap"><div class="contact-grid" style="display:grid;grid-template-columns:1fr 1fr;gap:34px;align-items:start">
  <div>
    <div class="eyebrow">Details</div>
    <h2>How to reach us</h2>
    <table class="data" style="margin-top:18px">
      <tbody>
        <tr><td><b>Phone and WhatsApp</b></td><td><a href="tel:{TEL}">{PHONE}</a><br><a href="tel:+256756514770">{PHONE2}</a></td></tr>
        <tr><td><b>Email</b></td><td><a href="mailto:{EMAIL}">{EMAIL}</a></td></tr>
        <tr><td><b>Address</b></td><td>{ADDRESS}</td></tr>
        <tr><td><b>Hours</b></td><td>Open 24 hours, every day</td></tr>
        <tr><td><b>Landmark</b></td><td>Look for the Karamaga Swamp Walk signpost, opposite Healing Wings</td></tr>
        <tr><td><b>Map</b></td><td><a href="{MAPS}">Open our Google Maps listing</a></td></tr>
      </tbody>
    </table>
    <div class="notice" style="margin-top:20px"><b>Partnerships and due diligence:</b> write to the email above with "Partnership" in the subject and we will send the project proposal and what records we hold.</div>
  </div>
  <div class="card">
    <h3>Send a message</h3>
    <p class="muted" style="font-size:14px">This form opens your email app with the message ready to send. Nothing is stored on this website.</p>
    <form id="contact">
      <div class="field"><label for="n">Your name</label><input id="n" name="name" required autocomplete="name"></div>
      <div class="field"><label for="e">Phone or email</label><input id="e" name="contact" required autocomplete="email"></div>
      <div class="field"><label for="s">What is it about?</label>
        <select id="s" name="subject">
          <option>Vehicle hire or safari</option>
          <option>Karamaga Swamp Walk</option>
          <option>Camping and outdoor gear</option>
          <option>Education support</option>
          <option>Community outreach</option>
          <option>Farming and livelihoods</option>
          <option>Partnership or funding</option>
          <option>Something else</option>
        </select></div>
      <div class="field"><label for="m">Message</label><textarea id="m" name="message" required></textarea></div>
      <button class="btn" type="submit">Open email draft</button>
      <p class="form-note">Prefer WhatsApp? <a href="{WHATSAPP}">Message us on {PHONE}</a>.</p>
    </form>
  </div>
</div></div></section>

<section class="alt"><div class="wrap"><div class="band">
  <h2>Visiting Fort Portal?</h2>
  <p>We are on the Fort Portal–Kamwenge Road, open around the clock. Call ahead to plan a safari, a swamp walk or a night under canvas.</p>
  <div class="hero-actions"><a class="btn gold" href="tel:{TEL}">Call {PHONE}</a>
  <a class="btn on-dark" href="{MAPS}">Get directions</a></div>
</div></div></section>
<script>
document.getElementById('contact').addEventListener('submit', function(e){{
  e.preventDefault();
  var n=document.getElementById('n').value, c=document.getElementById('e').value,
      s=document.getElementById('s').value, m=document.getElementById('m').value;
  var body='Name: '+n+'\\nContact: '+c+'\\nAbout: '+s+'\\n\\n'+m;
  window.location.href='mailto:{EMAIL}?subject='+encodeURIComponent('Website enquiry: '+s)+'&body='+encodeURIComponent(body);
}});
</script>"""
    page("contact.html", f"Contact us | {ORG_NAME}",
         f"Contact EasyDuke Foundation on the Fort Portal–Kamwenge Road, Uganda. Phone and WhatsApp {PHONE}, email {EMAIL}. Open 24 hours.",
         body, "contact.html", schema=org_schema())


def build_support_alias():
    # keep the old URL working rather than breaking any existing link
    doc = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<title>Support us | {ORG_NAME}</title>
<link rel="canonical" href="{BASE}/donate.html">
<meta http-equiv="refresh" content="0; url=donate.html">
<meta name="robots" content="noindex,follow">
</head><body style="font-family:system-ui;padding:40px">
<p>Supporting EasyDuke Foundation has moved to the <a href="donate.html">donate page</a>.</p>
</body></html>"""
    open("support.html", "w", encoding="utf-8").write(doc)


def build_sitemap(pages):
    import datetime as _dt
    stamp = _dt.date.today().isoformat()
    urls = "".join(
        f'  <url><loc>{BASE}/{p}</loc><lastmod>{stamp}</lastmod>'
        f'<changefreq>{"weekly" if p in ("index.html","news.html") else "monthly"}</changefreq>'
        f'<priority>{"1.0" if p=="index.html" else "0.9" if p.startswith("project-") or p in ("projects.html","donate.html","partnerships.html") else "0.7"}</priority></url>\n'
        for p in pages)
    open("sitemap.xml", "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
    open("robots.txt", "w", encoding="utf-8").write(
        "User-agent: *\nAllow: /\nDisallow: /support.html\n\n"
        "Sitemap: " + BASE + "/sitemap.xml\n"
        "Host: " + BASE + "\n")


def build_llms():
    lines = [
        "# EasyDuke Foundation",
        "",
        "> A community development organisation in Fort Portal, Western Uganda, running six programmes: special hire and safaris, the Karamaga Swamp Walk, camping and outdoor gear, education support for children, community outreach through Healing Wings, and farming and sustainable livelihoods. Trading income from tourism funds the community programmes.",
        "",
        "## Facts",
        f"- Location: {ADDRESS}. Open 24 hours.",
        f"- Phone and WhatsApp: {PHONE} / {PHONE2}",
        f"- Email: {EMAIL}",
        "- Google rating: 4.6 from 127 reviews",
        "- Founder and director: Pastor Abel (formal title to be confirmed)",
        "- Programmes: 01 Special Hire & Safaris; 02 Karamaga Swamp Walk; 03 Camping & Outdoor Gear; 04 Education Support; 05 Community Outreach (Healing Wings); 06 Farming & Sustainable Livelihoods",
        "- Crops on and around the site: coffee, bananas, cassava, avocado; bee keeping",
        "",
        "## How to read this site",
        "- Statistics are published only when verified. Indicators without a verified figure are shown as 'awaiting verification'.",
        "- Registration numbers, annual reports and financial statements are labelled as pending until the real documents exist.",
        "- Charitable donations and grants are described separately from commercial investment; no financial return is promised on a donation.",
        "- Children are not named, and photographs of children are described by scene only.",
        "",
        "## Pages",
    ]
    for p in ["index.html", "about.html", "projects.html", "impact.html", "partnerships.html",
              "transparency.html", "gallery.html", "news.html", "donate.html", "contact.html"]:
        label = p.replace(".html", "").replace("index", "home").capitalize()
        lines.append(f"- [{label}]({BASE}/{p})")
    for pr in PROJECTS:
        lines.append(f"- [{pr['title']}]({BASE}/project-{pr['slug']}.html)")
    open("llms.txt", "w", encoding="utf-8").write("\n".join(lines) + "\n")


def build_impact_data():
    os.makedirs("data", exist_ok=True)
    data = {
        "children_supported": None,
        "farmers_reached": None,
        "youth_trained": None,
        "households_reached": None,
        "conservation_activities": None,
        "jobs_created": None,
        "updated": "not yet verified",
        "_comment": "Set a number to publish it on impact.html. Leave null to show 'Awaiting verification'. Only enter figures checked against records."
    }
    with open("data/impact.json", "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2)


def build_404():
    body = phead("Page not found", "That page is not here",
                 "The link may be out of date, or the page may have moved. Everything the foundation publishes is reachable from the menu above.", "")
    body += f"""<section><div class="wrap">
  <div class="grid g3">
    <a class="card" href="index.html"><div class="ico">1</div><h3>Start again from home</h3><p>The homepage lists the programmes, the impact dashboard and how to reach the team.</p></a>
    <a class="card" href="projects.html"><div class="ico">2</div><h3>Our programmes</h3><p>Education, conservation, camping, community welfare, farming and tour services, each described in full.</p></a>
    <a class="card" href="contact.html"><div class="ico">3</div><h3>Talk to a person</h3><p>Call, email or message the foundation on WhatsApp and someone will point you to the right page.</p></a>
  </div>
</div></section>"""
    page("404.html", f"Page not found | {ORG_NAME}",
         "This page does not exist. Find EasyDuke Foundation's programmes, impact dashboard and contact details.",
         body, "")
    # a 404 should never be indexed
    html = open("404.html", encoding="utf-8").read()
    if '<meta name="robots"' not in html:
        html = html.replace("</head>", '<meta name="robots" content="noindex,follow">\n</head>', 1)
        open("404.html", "w", encoding="utf-8").write(html)


def main():
    build_home()
    build_about()
    build_projects()
    build_project_pages()
    build_impact()
    build_partnerships()
    build_donate()
    build_transparency()
    build_news()
    build_gallery()
    build_contact()
    build_support_alias()
    build_404()

    pages = ["index.html", "about.html", "projects.html", "impact.html", "partnerships.html",
             "donate.html", "transparency.html", "news.html", "gallery.html", "contact.html"] + \
            [f"project-{p['slug']}.html" for p in PROJECTS]
    build_sitemap(pages)
    build_llms()
    build_impact_data()

    with open("styles.css", "w", encoding="utf-8") as fh:
        fh.write(CSS)

    print(f"built {len(pages)} pages + styles.css + sitemap.xml + robots.txt + llms.txt + data/impact.json")


if __name__ == "__main__":
    main()
