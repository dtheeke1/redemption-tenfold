#!/usr/bin/env python3
"""Builds the artist pages and the scar cover-up page from content.json.
Run from the repo root:  python3 tools/build_pages.py
The pages also re-read content.json when they load, so admin edits show up
even if this script isn't re-run; re-running just refreshes what Google sees first."""
import json, html, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
c = json.load(open(os.path.join(ROOT, 'content.json')))
E = lambda s: html.escape(s or '', quote=True)
SITE = 'https://redemptiontenfold.com'
ct = c.get('contact', {})
PHONE = ct.get('phone', '(906) 792-6001'); TEL = '+1' + ''.join(ch for ch in PHONE if ch.isdigit())[-10:]
EMAIL = ct.get('email', 'Tenfoldtattoo@gmail.com'); VAGARO = ct.get('vagaro', 'https://www.vagaro.com/redemptiontenfold')
ADDR1, ADDR2 = ct.get('address_line1', '1112 10th Street'), ct.get('address_line2', 'Menominee, MI 49858')
HOURS = c.get('hours', {})

CSS = """
:root{--gold:#c9a84c;--gold-hi:#e8c05a;--black:#080808;--dark:#0f0f0f;--panel:#131313;--text:#ccc8c0;--muted:#8a857c;--border:#1e1e1e}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}body{background:var(--black);color:var(--text);font:300 16px/1.9 Montserrat,sans-serif;-webkit-font-smoothing:antialiased}
a{color:var(--gold)}img{max-width:100%;display:block}
.serif{font-family:'Cormorant Garamond',serif}
nav{position:sticky;top:0;z-index:50;display:flex;justify-content:space-between;align-items:center;padding:.9rem clamp(1.25rem,4vw,4rem);background:rgba(8,8,8,.92);backdrop-filter:blur(10px);border-bottom:1px solid var(--border)}
.logo{display:flex;gap:.8rem;align-items:center;text-decoration:none}
.mark{width:32px;height:32px;border:1px solid rgba(201,168,76,.6);display:grid;place-items:center;font-family:'Cormorant Garamond',serif;color:var(--gold);font-size:.9rem}
.lname{font-family:'Cormorant Garamond',serif;color:var(--gold);letter-spacing:.32em;text-transform:uppercase;font-size:1rem}
.btn{display:inline-block;border:1px solid var(--gold);color:var(--gold);text-decoration:none;font-size:.62rem;letter-spacing:.3em;text-transform:uppercase;padding:.95rem 2.1rem;font-weight:500;transition:.3s}
.btn:hover,.btn.solid{background:var(--gold);color:var(--black)}.btn.solid:hover{background:var(--gold-hi)}
.wrap{max-width:1180px;margin:0 auto;padding:0 clamp(1.25rem,4vw,3rem)}
.crumbs{font-size:.62rem;letter-spacing:.22em;text-transform:uppercase;color:var(--muted);padding:2rem 0 0}.crumbs a{color:var(--muted);text-decoration:none}.crumbs a:hover{color:var(--gold)}
header.hero{display:grid;grid-template-columns:auto 1fr;gap:2.5rem;align-items:center;padding:3rem 0 3.5rem;border-bottom:1px solid var(--border)}
.head{width:150px;height:150px;border-radius:50%;object-fit:cover;object-position:center top;border:2px solid rgba(201,168,76,.5)}
.eyebrow{font-size:.7rem;letter-spacing:.32em;text-transform:uppercase;color:var(--gold);font-weight:500;margin-bottom:.6rem}
h1{font-family:'Cormorant Garamond',serif;font-weight:300;font-size:clamp(2.4rem,5vw,4rem);line-height:1.05;color:#fff}
h1 em{color:var(--gold)}
.sub{color:var(--gold);font-size:.74rem;letter-spacing:.2em;text-transform:uppercase;margin-top:.7rem;font-weight:500;line-height:1.7}
.actions{display:flex;gap:.8rem;flex-wrap:wrap;margin-top:1.6rem}
section{padding:3.5rem 0;border-bottom:1px solid var(--border)}
h2{font-family:'Cormorant Garamond',serif;font-weight:300;font-size:clamp(1.8rem,3vw,2.4rem);margin-bottom:1.5rem;color:#fff}h2 em{color:var(--gold)}
h3{font-family:'Cormorant Garamond',serif;font-weight:400;font-size:1.35rem;color:#fff;margin:1.6rem 0 .4rem}
.bio{columns:2;column-gap:3.5rem}.bio p{break-inside:avoid;margin-bottom:1.1rem;font-size:.92rem}
.prose p{font-size:.95rem;margin-bottom:1.1rem;max-width:760px}
.creds{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:.7rem 2.5rem;list-style:none}
.creds li{display:flex;gap:.75rem;font-size:.86rem;line-height:1.6}.creds li:before{content:'✦';color:var(--gold);font-size:.6rem;line-height:2.4}
.gal{columns:4;column-gap:10px}.gal a{display:block;margin-bottom:10px;break-inside:avoid;overflow:hidden;background:#0d0d0d}
.gal img{width:100%;height:auto;transition:transform .6s,filter .4s;filter:brightness(.93)}.gal a:hover img{transform:scale(1.04);filter:brightness(1)}
.cta{text-align:center;padding:4.5rem 0}.cta p{max-width:560px;margin:0 auto 2rem}
.other{display:flex;align-items:center;gap:1rem;text-decoration:none;border:1px solid var(--border);padding:1rem 1.4rem;max-width:420px;margin:0 auto}
.other img{width:56px;height:56px;border-radius:50%;object-fit:cover;object-position:center top}.other b{color:#fff;font-family:'Cormorant Garamond',serif;font-weight:400;font-size:1.25rem;display:block}
.other small{color:var(--gold);font-size:.58rem;letter-spacing:.2em;text-transform:uppercase}
footer{padding:3rem 0 6rem;font-size:.85rem;color:var(--muted)}footer .cols{display:grid;grid-template-columns:repeat(3,1fr);gap:2rem}
footer h4{font-size:.6rem;letter-spacing:.35em;text-transform:uppercase;color:var(--gold);font-weight:500;margin-bottom:.8rem}footer a{color:var(--text);text-decoration:none}footer a:hover{color:var(--gold)}
.faq details{border-top:1px solid var(--border);padding:1.2rem 0}.faq details:last-child{border-bottom:1px solid var(--border)}
.faq summary{cursor:pointer;font-family:'Cormorant Garamond',serif;font-size:1.25rem;color:#fff;list-style:none}.faq summary::-webkit-details-marker{display:none}
.faq summary:after{content:'+';float:right;color:var(--gold)}.faq details[open] summary:after{content:'–'}.faq details p{margin-top:.7rem;font-size:.92rem}
.lb{position:fixed;inset:0;background:rgba(5,5,5,.97);display:none;align-items:center;justify-content:center;z-index:100}.lb.open{display:flex}
.lb img{max-width:92vw;max-height:86vh;object-fit:contain}.lb button{position:absolute;background:none;border:1px solid rgba(201,168,76,.4);color:var(--gold);width:48px;height:48px;font-size:1.3rem;cursor:pointer}
.lb .x{top:1rem;right:1rem}.lb .p{left:1rem;top:50%}.lb .n{right:1rem;top:50%}
:focus-visible{outline:2px solid var(--gold);outline-offset:3px}
@media(max-width:860px){header.hero{grid-template-columns:1fr;text-align:left}.head{width:110px;height:110px}.bio{columns:1}.gal{columns:2;column-gap:8px}.gal a{margin-bottom:8px}footer .cols{grid-template-columns:1fr}.lname{font-size:.8rem;letter-spacing:.22em}.nav-book{display:none}}
"""

def page(slug, title, desc, body, ld, og_img):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/><meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}"/>
<link rel="canonical" href="{SITE}/{slug}/"/>
<meta name="theme-color" content="#080808"/>
<meta property="og:type" content="profile"/><meta property="og:site_name" content="Redemption TenFold Tattoo"/>
<meta property="og:title" content="{E(title)}"/><meta property="og:description" content="{E(desc)}"/>
<meta property="og:url" content="{SITE}/{slug}/"/><meta property="og:image" content="{SITE}/{og_img}"/><meta name="twitter:card" content="summary_large_image"/>
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' fill='%23080808'/%3E%3Crect x='4' y='4' width='56' height='56' fill='none' stroke='%23c9a84c' stroke-width='2'/%3E%3Ctext x='32' y='43' font-family='Georgia,serif' font-size='28' fill='%23c9a84c' text-anchor='middle'%3ERT%3C/text%3E%3C/svg%3E"/>
<link rel="preconnect" href="https://fonts.googleapis.com"/><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;1,300&family=Montserrat:wght@300;400;500&display=swap" rel="stylesheet"/>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}</style>
</head>
<body>
<nav><a class="logo" href="../" aria-label="Redemption TenFold home"><span class="mark">RT</span><span class="lname">Redemption TenFold</span></a><a class="btn nav-book" href="{E(VAGARO)}" target="_blank" rel="noopener">Book Now</a></nav>
<main class="wrap">
{body}
</main>
<footer class="wrap"><div class="cols">
<div><h4>Redemption TenFold Tattoo</h4><p>{E(ADDR1)}<br>{E(ADDR2)}<br>Just across the bridge from Marinette, WI</p></div>
<div><h4>Hours</h4><p>{E(HOURS.get('open','Tue – Sat · 10am – 6pm'))}<br>{E(HOURS.get('closed','Sun &amp; Mon · Closed'))}</p></div>
<div><h4>Contact</h4><p><a href="tel:{TEL}">{E(PHONE)}</a><br><a href="mailto:{E(EMAIL)}">{E(EMAIL)}</a><br><a href="{E(VAGARO)}" target="_blank" rel="noopener">Book on Vagaro</a></p></div>
</div><p style="margin-top:2rem"><a href="../">← Back to Redemption TenFold</a> &nbsp;·&nbsp; <a href="../adam-zimmerman/">Adam Zimmerman</a> &nbsp;·&nbsp; <a href="../eric-ebbole/">Eric Ebbole</a> &nbsp;·&nbsp; <a href="../scar-cover-up-tattoos/">Scar cover-ups</a></p></footer>
<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="Photo viewer"><button class="x" aria-label="Close">×</button><button class="p" aria-label="Previous">‹</button><img alt=""/><button class="n" aria-label="Next">›</button></div>
<script>
(function(){{
  const lb=document.getElementById('lb'),im=lb.querySelector('img');let list=[],i=0;
  const show=k=>{{i=(k+list.length)%list.length;im.src=list[i].href;im.alt=list[i].querySelector('img').alt;}};
  document.addEventListener('click',e=>{{const a=e.target.closest('.gal a');if(!a)return;e.preventDefault();list=[...a.parentNode.querySelectorAll('a')];show(list.indexOf(a));lb.classList.add('open');}});
  lb.querySelector('.x').onclick=()=>lb.classList.remove('open');lb.querySelector('.p').onclick=()=>show(i-1);lb.querySelector('.n').onclick=()=>show(i+1);
  lb.addEventListener('click',e=>{{if(e.target===lb)lb.classList.remove('open')}});
  document.addEventListener('keydown',e=>{{if(!lb.classList.contains('open'))return;if(e.key==='Escape')lb.classList.remove('open');if(e.key==='ArrowLeft')show(i-1);if(e.key==='ArrowRight')show(i+1);}});
}})();
</script>
<script>{{RUNTIME}}</script>
</body></html>
"""

def gallery(a, name):
    return '\n'.join(f'<a href="../{E(p)}"><img src="../{E(p)}" alt="{E(name)} tattoo {i+1} — Redemption TenFold Tattoo, Menominee, MI" loading="lazy" decoding="async" onerror="this.parentNode.remove()"/></a>' for i, p in enumerate(a.get('photos', [])))

ARTISTS = {
 'adam': dict(slug='adam-zimmerman', head='images/adamz.jpg', og='images/adam-hero.jpg',
   blurb='Award-winning tattoo artist and co-owner of Redemption TenFold in Menominee, MI. Ink Wars 1v1 champion known for black & grey realism, portraits, horror, illustrative work and scar cover-ups.'),
 'eric': dict(slug='eric-ebbole', head='images/eric-ebbole.jpg', og='images/eric-5.jpg',
   blurb='Master tattoo artist tattooing since 1986 and co-owner of Redemption TenFold in Menominee, MI. Black & grey and full color in every size and style.'),
}
RUNTIME_ARTIST = """
(async function(){try{const r=await fetch('../content.json?v='+Date.now(),{cache:'no-store'});if(!r.ok)return;const c=await r.json();const a=c[KEY];if(!a)return;
const esc=s=>{const d=document.createElement('div');d.textContent=s||'';return d.innerHTML};
if(a.title)document.getElementById('a-title').textContent=a.title;
if(a.bio_paragraphs&&a.bio_paragraphs.length)document.getElementById('a-bio').innerHTML=a.bio_paragraphs.map(p=>'<p>'+esc(p)+'</p>').join('');
if(a.creds&&a.creds.length)document.getElementById('a-creds').innerHTML=a.creds.map(x=>'<li>'+esc(x)+'</li>').join('');
if(a.photos&&a.photos.length)document.getElementById('a-gal').innerHTML=a.photos.map((p,i)=>'<a href="../'+esc(p)+'"><img src="../'+esc(p)+'" alt="'+esc(a.name)+' tattoo '+(i+1)+' — Redemption TenFold Tattoo, Menominee, MI" loading="lazy" decoding="async" onerror="this.parentNode.remove()"/></a>').join('');
const pl=document.getElementById('a-port');if(pl&&a.portfolio_url){pl.href=a.portfolio_url;}
}catch(e){}})();"""

for key, meta in ARTISTS.items():
    a = c[key]; name = a['name']; first = name.split()[0]; other_key = 'eric' if key == 'adam' else 'adam'; o = c[other_key]; om = ARTISTS[other_key]
    contact = f"mailto:{a['email']}" if a.get('email') else f"mailto:{EMAIL}"
    title = f"{name} — Tattoo Artist in Menominee, MI | Redemption TenFold Tattoo"
    desc = meta['blurb'] + ' View his portfolio and book on Vagaro.'
    body = f"""
<p class="crumbs"><a href="../">Redemption TenFold</a> / <a href="../#artists">Artists</a> / {E(name)}</p>
<header class="hero">
  <img class="head" src="../{meta['head']}" alt="{E(name)}, tattoo artist at Redemption TenFold" width="150" height="150"/>
  <div>
    <p class="eyebrow">Tattoo Artist · Menominee, Michigan</p>
    <h1>{E(name)}</h1>
    <p class="sub" id="a-title">{E(a.get('title',''))}</p>
    <div class="actions"><a class="btn solid" href="{E(VAGARO)}" target="_blank" rel="noopener">Book with {E(first)}</a><a class="btn" href="{E(contact)}">Contact {E(first)}</a></div>
  </div>
</header>
<section><h2>About <em>{E(first)}</em></h2><div class="bio" id="a-bio">{''.join(f'<p>{E(p)}</p>' for p in a.get('bio_paragraphs', []))}</div></section>
<section><h2>Awards &amp; <em>experience</em></h2><ul class="creds" id="a-creds">{''.join(f'<li>{E(x)}</li>' for x in a.get('creds', []))}</ul></section>
<section><h2>Tattoos by <em>{E(first)}</em></h2><div class="gal" id="a-gal">{gallery(a, name)}</div>
<p style="margin-top:1.6rem"><a id="a-port" class="btn" href="{E(a.get('portfolio_url',''))}" target="_blank" rel="noopener">Full portfolio</a></p></section>
<div class="cta"><h2>Ready to sit with <em>{E(first)}</em>?</h2><p>Book through Vagaro, call <a href="tel:{TEL}">{E(PHONE)}</a>, or email <a href="mailto:{E(EMAIL)}">{E(EMAIL)}</a>. Redemption TenFold is at {E(ADDR1)}, {E(ADDR2)} — just across the bridge from Marinette, WI.</p>
<a class="btn solid" href="{E(VAGARO)}" target="_blank" rel="noopener">Book with {E(first)}</a>
<p style="margin-top:3rem;font-size:.62rem;letter-spacing:.3em;text-transform:uppercase;color:var(--muted)">Also at Redemption TenFold</p>
<a class="other" href="../{om['slug']}/"><img src="../{om['head']}" alt=""/><div><b>{E(o['name'])}</b><small>{E((o.get('title') or '').split('·')[0].strip())}</small></div></a></div>
"""
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Person", "@id": f"{SITE}/{meta['slug']}/#person", "name": name, "jobTitle": (a.get('title') or '').split('·')[0].strip(),
         "description": meta['blurb'], "image": f"{SITE}/{meta['head']}", "url": f"{SITE}/{meta['slug']}/",
         "worksFor": {"@type": "TattooParlor", "@id": f"{SITE}/#studio", "name": "Redemption TenFold Tattoo",
                      "address": {"@type": "PostalAddress", "streetAddress": ADDR1, "addressLocality": "Menominee", "addressRegion": "MI", "postalCode": "49858", "addressCountry": "US"},
                      "telephone": TEL},
         **({"sameAs": [a['portfolio_url']]} if 'instagram.com' in (a.get('portfolio_url') or '') else {}),
         **({"award": a['creds'][:4]} if key == 'adam' else {})},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Redemption TenFold Tattoo", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": name, "item": f"{SITE}/{meta['slug']}/"}]}]}
    out = page(meta['slug'], title, desc, body, ld, meta['og']).replace('{RUNTIME}', RUNTIME_ARTIST.replace('KEY', repr(key)))
    os.makedirs(os.path.join(ROOT, meta['slug']), exist_ok=True)
    open(os.path.join(ROOT, meta['slug'], 'index.html'), 'w').write(out)

# ---- Scar & cover-up page ----
FAQ = [
 ("Can every scar be tattooed over?", "Many can, but not all. Texture, thickness, colour and how the scar has healed all matter. Send a clear, well-lit photo of the area and Adam will tell you honestly what's possible before you book."),
 ("How long after surgery or an injury should I wait?", "The scar needs to be fully healed and settled before it's tattooed. That timeline is different for everyone, so check with your doctor first, then bring the area in for a consultation."),
 ("Does tattooing over a scar hurt more?", "It can feel different from tattooing normal skin — some scars are more sensitive and some have less feeling. Your artist will go at a pace that works for you."),
 ("Can you cover an old tattoo I don't like?", "Ask us. Send clear photos of the existing piece and we'll tell you honestly what's possible and what a new design would need to hide it."),
 ("How do I start?", "Book a consultation on Vagaro, call the studio, or email photos of the area with a short note about what you have in mind."),
]
cover_body = f"""
<p class="crumbs"><a href="../">Redemption TenFold</a> / Scar &amp; cover-up tattoos</p>
<header class="hero" style="grid-template-columns:1fr">
  <div>
    <p class="eyebrow">Menominee, MI · Marinette, WI area</p>
    <h1>Scar &amp; <em>cover-up</em> tattoos</h1>
    <p class="sub">Thoughtful, custom work over scars, trauma-affected skin and old tattoos</p>
    <div class="actions"><a class="btn solid" href="{E(VAGARO)}" target="_blank" rel="noopener">Book a consultation</a><a class="btn" href="tel:{TEL}">Call {E(PHONE)}</a></div>
  </div>
</header>
<section class="prose"><h2>Turn a scar into something <em>you chose</em></h2>
<p>For a lot of people a tattoo is about healing as much as self-expression — covering a surgical scar, marking the end of something hard, or taking back skin that carries a memory you'd rather not see every day. At Redemption TenFold we treat that work with the care it deserves.</p>
<p>Adam Zimmerman, co-owner and lead artist, is experienced in tattooing over scars and trauma-affected skin. These projects take patience, technical knowledge and careful planning: scar tissue takes ink differently from normal skin, and a good design works with the texture and shape of the scar instead of fighting it.</p>
<p>The same thinking applies if you're hoping to cover an old tattoo: a strong cover-up isn't just darker ink on top — it's a new design built around what's already there. Send photos and we'll tell you honestly what's possible.</p></section>
<section class="prose"><h2>How it <em>works</em></h2>
<h3>1. Send photos</h3><p>A clear, well-lit photo of the scar or old tattoo (and the skin around it), plus a short note about what you'd like.</p>
<h3>2. Consultation</h3><p>We look at the area together, talk through ideas and placement, and give you an honest answer about what will work.</p>
<h3>3. Custom design</h3><p>Your piece is drawn for your skin — never a copy of someone else's tattoo.</p>
<h3>4. Session &amp; aftercare</h3><p>A deposit holds your appointment. You'll leave with clear aftercare instructions, and we're a call away while it heals.</p></section>
<section class="faq"><h2>Common <em>questions</em></h2>{''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in FAQ)}</section>
<div class="cta"><h2>Talk to us about your <em>scar or cover-up</em></h2><p>Redemption TenFold Tattoo is at {E(ADDR1)}, {E(ADDR2)} — just across the bridge from Marinette, WI. Open {E(HOURS.get('open','Tue – Sat · 10am – 6pm'))}.</p>
<a class="btn solid" href="{E(VAGARO)}" target="_blank" rel="noopener">Book a consultation</a>
<p style="margin-top:3rem;font-size:.62rem;letter-spacing:.3em;text-transform:uppercase;color:var(--muted)">Meet the artist</p>
<a class="other" href="../adam-zimmerman/"><img src="../images/adamz.jpg" alt=""/><div><b>{E(c['adam']['name'])}</b><small>Scar &amp; cover-up tattooing</small></div></a></div>
"""
cover_ld = {"@context": "https://schema.org", "@graph": [
  {"@type": "Service", "name": "Scar and cover-up tattoos", "serviceType": "Scar cover-up tattooing",
   "provider": {"@type": "TattooParlor", "@id": f"{SITE}/#studio", "name": "Redemption TenFold Tattoo"},
   "areaServed": ["Menominee, MI", "Marinette, WI", "Peshtigo, WI", "Escanaba, MI", "Green Bay, WI"], "url": f"{SITE}/scar-cover-up-tattoos/"},
  {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
  {"@type": "BreadcrumbList", "itemListElement": [
     {"@type": "ListItem", "position": 1, "name": "Redemption TenFold Tattoo", "item": f"{SITE}/"},
     {"@type": "ListItem", "position": 2, "name": "Scar & cover-up tattoos", "item": f"{SITE}/scar-cover-up-tattoos/"}]}]}
out = page('scar-cover-up-tattoos', 'Scar & Cover-Up Tattoos in Menominee, MI | Redemption TenFold Tattoo',
           'Custom tattoos over scars, trauma-affected skin and old tattoos in Menominee, MI, near Marinette, WI. Experienced, careful cover-up work by Adam Zimmerman at Redemption TenFold.',
           cover_body, cover_ld, 'images/adam-hero.jpg').replace('{RUNTIME}', '').replace('og:type" content="profile"', 'og:type" content="website"')
os.makedirs(os.path.join(ROOT, 'scar-cover-up-tattoos'), exist_ok=True)
open(os.path.join(ROOT, 'scar-cover-up-tattoos', 'index.html'), 'w').write(out)

# ---- sitemap + robots ----
import datetime
today = datetime.date.today().isoformat()
urls = ['', 'adam-zimmerman/', 'eric-ebbole/', 'scar-cover-up-tattoos/']
open(os.path.join(ROOT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
  ''.join(f'  <url><loc>{SITE}/{u}</loc><lastmod>{today}</lastmod></url>\n' for u in urls) + '</urlset>\n')
open(os.path.join(ROOT, 'robots.txt'), 'w').write(f"User-agent: *\nAllow: /\nDisallow: /admin/\n\nSitemap: {SITE}/sitemap.xml\n")
print('built:', [ARTISTS[k]['slug'] for k in ARTISTS] + ['scar-cover-up-tattoos', 'sitemap.xml', 'robots.txt'])
