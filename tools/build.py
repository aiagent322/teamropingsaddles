#!/usr/bin/env python3
"""Builds TeamRopingSaddles.com into ../site. Every fact carries its source link.
Run: python3 tools/build.py"""
import json, os, html, re, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import S, QA

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
BASE = 'https://teamropingsaddles.com'
CHECKED = 'December 28, 2026'
e = html.escape

NRS_CACTUS = 'https://nrsworld.com/products/relentless-rough-out-team-roper-saddle'
CACTUS = 'https://www.cactussaddlery.com/'
MARTIN = 'https://www.martinsaddlery.com/collections/roping-saddles'
MARTIN_C = 'https://www.martinsaddlery.com/pages/contact'
NRS_STORE = 'https://nrsworld.com/pages/nrs-store-wickenburg'
AZH = 'https://arizonahighways.com/article/arizona-highways-tack-shop'
DMARTIN = 'https://teamropingjournal.com/?p=13097'
BRAZILE = 'https://teamropingjournal.com/roping-tips/brazile-how-your-saddle-should-fit-each-horse/'
USU = 'https://extension.usu.edu/equine/research/selecting-a-saddle-to-fit-the-rider'
WH = 'https://westernhorseman.com/horsemanship/if-the-saddle-fits-ride-it/'
UKY = 'https://afs.ca.uky.edu/files/western_saddles.pdf'
ROPES = 'https://precisionropes.com/en-us/guides/head-ropes-vs-heel-ropes'
CUS = 'https://certifiedusedsaddles.com'
TRAI = 'https://www.teamroping.ai/'

def src(url, label):
    return f'<a class="src" href="{url}" rel="noopener" target="_blank">Source: {e(label)}</a>'

def ext(url, label, cls=''):
    return f'<a class="{cls}" href="{url}" rel="noopener" target="_blank">{e(label)}</a>'

NAV = [('history.html', 'History'), ('types.html', 'Types'), ('horn-wraps.html', 'Horn Wraps'),
       ('stirrups.html', 'Stirrups'), ('saddle-pads.html', 'Pads'), ('accessories.html', 'Accessories'),
       ('fit-guide.html', 'Fit'), ('care.html', 'Care'), ('questions.html', 'Q&amp;A'), ('videos.html', 'Videos'),
       ('manufacturers.html', 'Directory'), ('custom-saddles.html', 'Custom'), ('compare.html', 'Compare')]

PAGES = []

def finish(doc):
    """Link to the served (extensionless) URLs, use root paths, and size images."""
    doc = doc.replace('href="index.html"', 'href="/"')
    doc = re.sub(r'href="([a-z0-9-]+)\.html"', r'href="/\1"', doc)
    doc = re.sub(r'(href|src)="(styles\.css|img/|js/)', r'\1="/\2', doc)
    def size(m):
        w, h = Image.open(os.path.join(ROOT, m.group(1))).size
        return f'src="/{m.group(1)}" width="{w}" height="{h}"'
    return re.sub(r'src="/(img/[^"]+)"', size, doc)

NETWORK = [('westernsaddles.ai', 'WesternSaddles.ai'), ('certifiedusedsaddles.com', 'CertifiedUsedSaddles.com'),
           ('reiningsaddles.com', 'ReiningSaddles.com'), ('cuttingsaddles.com', 'CuttingSaddles.com'),
           ('cowhorsessaddles.com', 'CowHorsesSaddles.com'), ('ranchhorsesaddles.com', 'RanchHorseSaddles.com'),
           ('reininghorses.ai', 'ReiningHorses.ai')]

def network():
    return ''.join(f'<a href="https://{d}/">{n}</a>' for d, n in NETWORK)

def page(name, title, desc, body, script=''):
    if name != '404.html':
        PAGES.append((name, title, desc))
    path = '' if name == 'index.html' else name[:-5]
    nav = ''.join(f'<a href="{h}"{" aria-current=page" if h == name else ""}>{t}</a>' for h, t in NAV)
    doc = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{BASE}/{path}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website"><meta property="og:url" content="{BASE}/{path}">
<meta property="og:image" content="{BASE}/img/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">{'<meta name="robots" content="noindex">' if name == '404.html' else ''}
<link rel="stylesheet" href="styles.css">
</head><body>
<header><a class="brand" href="index.html">TeamRoping<b>Saddles</b></a>
<a class="btn near" href="near-me.html">Near Me</a>
<button class="menu" aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav">{nav}</nav></header>
<main>{body}</main>
<footer><p>{ext(TRAI, "Find a roping on TeamRoping.ai")}</p>
<h2>The Saddle Network</h2><p class="net">{network()}</p>
<p>Prices, addresses and specs were checked {CHECKED}. Confirm them with the seller before you buy or drive.</p></footer>
<script>var m=document.querySelector('.menu');m.onclick=function(){{var o=document.getElementById('nav').classList.toggle('open');m.setAttribute('aria-expanded',o)}}</script>
{script}</body></html>'''
    open(os.path.join(ROOT, name), 'w').write(finish(doc))

def slug(q):
    return re.sub(r'[^a-z0-9]+', '-', q.lower()).strip('-')

def card(href, img, title, text):
    pic = f'<img src="{img}" alt="" loading="lazy">' if img else ''
    return f'<a class="card" href="{href}">{pic}<span><h3>{title}</h3><p>{text}</p></span></a>'

def build():
    total = sum(len(v) for v in QA.values())
    page('index.html', 'Team Roping Saddles: History, Types, Gear and Answers',
      'Learn team roping saddles: history, saddle types, horn wraps, stirrups, pads, accessories, fit and care, with sourced questions and answers.',
      f'''<section class="hero"><img src="img/hero.webp" alt="Roughout leather roping saddle, side view">
<div><h1>Know your roping saddle</h1><p>History, types, gear, fit and {total} answered questions for headers and heelers.</p>
<p><a class="btn" href="questions.html">Questions &amp; Answers</a> <a class="btn ghost" href="near-me.html">Near Me Search</a></p></div></section>
<h2>Learn the saddle</h2><div class="grid four">
{card("history.html", "img/history.webp", "History", "Vaqueros to the modern roper")}
{card("types.html", "img/types.webp", "Saddle Types", "Parts, trees and rigging")}
{card("horn-wraps.html", "img/horn.webp", "Horn Wraps", "Rubber, mule hide and elk")}
{card("stirrups.html", "img/stirrup.webp", "Stirrups", "Shapes, sizing and fit")}
{card("saddle-pads.html", "img/pads.webp", "Saddle Pads", "Thickness and care")}
{card("accessories.html", "img/gear.webp", "Accessories", "Cinches, collars and boots")}
{card("fit-guide.html", "", "Fit", "Tree, seat and warning signs")}
{card("care.html", "", "Care", "Leather and pads")}</div>
<h2>Makers and prices</h2><p><a class="btn" href="manufacturers.html">Open the saddle maker directory</a></p><div class="marks"><a href="custom-saddles.html">Custom makers</a><a href="near-me.html">Near me</a></div>''')

    def block(cat):
        return ''.join(f'<section class="qa" id="{slug(q)}"><h3>{e(q)}</h3><p>{e(a)}</p>{src(*S[s]) if s else ""}</section>' for q, a, s in QA[cat])

    ALT = {'horn': 'Roping saddle horn with a black rubber wrap',
           'stirrup': 'Rawhide-covered roping stirrup, front and side views',
           'pads': 'Woven western saddle pad with a leather wear patch',
           'history': 'Tooled leather western saddle, side view'}
    def topic(name, title, desc, h1, img, cats, extra=''):
        body = f'<h1>{h1}</h1>' + (f'<img class="lead" src="img/{img}.webp" alt="{ALT.get(img, h1)}">' if img else '')
        for c in cats:
            body += (f'<h2>{c}</h2>' if len(cats) > 1 else '') + block(c)
        page(name, title, desc, body + extra + '<p><a class="btn" href="questions.html">All questions</a></p>')

    timeline = [('8th century', 'Saddles with a substantial fork and cantle arrive in Spain with the Moors.', 'cow'),
        ('16th century', 'Vaqueros in Mexico adapt these saddles and add a horn for roping.', 'cow'),
        ('1800s', 'Center-fire rigging is common, including on Pony Express saddles.', 'ws'),
        ('Late 1800s', 'California treemakers widen and reshape tree bars.', 'storm'),
        ('Around 1915', 'Brass rigging hardware becomes more common.', 'ws'),
        ('20th century', 'Bill Hubbard and Walt Youngman modernize tree design.', 'storm')]
    topic('history.html', 'History of the Western and Team Roping Saddle',
      'How the roping saddle developed: Spanish and vaquero roots, the saddle horn, the dally, California treemakers and the start of team roping.',
      'History', 'history', ['History'], '<h2>Timeline</h2><ul class="list">' + ''.join(f'<li><b>{d}:</b> {x} {src(*S[s])}</li>' for d, x, s in timeline) + '</ul>')
    topic('types.html', 'Saddle Types, Parts, Trees and Rigging for Ropers',
      'Roping saddle parts, western saddle types, horn styles, tree materials and full, 7/8 and double rigging explained, with a source for each.',
      'Saddle types', 'types', ['Parts and types', 'Trees and rigging'])
    topic('horn-wraps.html', 'Saddle Horn Wraps: Rubber, Mule Hide and Elk',
      'Why ropers wrap the saddle horn, rubber versus slick horn materials, laying a base and cutting wrap from an inner tube. Sourced answers.',
      'Horn wraps', 'horn', ['Horn wraps'])
    topic('stirrups.html', 'Roping Stirrups: Shapes, Sizing, Materials and Fit',
      'Visalia, Moran, bell, oxbow and flat-bottom stirrups: how to measure them, what they are made of, what they weigh and how they should fit.',
      'Stirrups', 'stirrup', ['Stirrups'])
    topic('saddle-pads.html', 'Saddle Pads for Roping: Thickness, Fit and Care',
      'What roping saddle pads are made of, common thicknesses, matching a pad to your horse, and how to wash and dry a wool felt pad safely.',
      'Saddle pads', 'pads', ['Saddle pads'])
    topic('accessories.html', 'Roping Tack Accessories: Cinches, Collars, Boots',
      'Back cinches, hobbles, latigos, breast collars, tie-downs, splint and skid boots and roping gloves: what each one does for a roper.',
      'Accessories', 'gear', ['Cinches and accessories', 'Team roping and safety'])
    topic('care.html', 'Roping Saddle and Saddle Pad Care and Cleaning',
      'Clean and keep your roping saddle and wool pad: castile and saddle soap, pad washing and drying, leather wear strips and gear checks.',
      'Care', '', ['Care'])

    page('custom-saddles.html', 'Custom Roping Saddle Makers and Saddle Shops',
      'Custom saddle makers and shops with published ties to roping, plus what to bring when you order a custom team roping saddle built to fit.',
      f'''<h1>Custom saddles</h1><div class="grid">
<div class="box"><h3>Geno's Custom Saddles</h3><p>401 E. Allen Street, Tombstone, Arizona. Owner and saddle maker Geno D'Ambrose.</p><p>{ext("https://deambrose.com", "deambrose.com")}</p>{src(AZH, "Arizona Highways")}</div>
<div class="box"><h3>Troy West</h3><p>Azle, Texas. Raised around calf roping and team roping.</p>{src("https://westernsaddles.ai/makers/western-saddle-makers-guide.html", "WesternSaddles.ai makers guide")}</div>
<div class="box"><h3>Martin Custom Team Roper</h3><p>A factory model line from Martin Saddlery in Greenville, Texas.</p>{src(MARTIN, "Martin Saddlery")}</div></div>
<h2>Bring this to your order</h2><ul class="list"><li>Your seat size in a saddle you already ride well</li><li>Photos and measurements of the horse's back and withers</li>
<li>Whether you head, heel or both</li><li>Your budget, and ask for the delivery date in writing</li></ul>''')

    from makers import M, S as MS
    def money(x):
        if x['lo'] is None: return 'Call for price'
        if x['hi'] and x['hi'] != x['lo']: return f"${x['lo']:,} to ${x['hi']:,}"
        return f"From ${x['lo']:,}" if 'start' in x['note'] or 'from' in x['note'].lower() or x['s'] in ('js','fr','rs','mart','sting','wayne') else f"${x['lo']:,}"
    def state(x):
        f = re.search(r'\b(AZ|AL|CA|CO|MT|NM|OK|PA|TN|TX|UT)\b', x['place'])
        return f.group(1) if f else {'Texas': 'TX', 'Montana': 'MT'}.get(x['place'], '')
    cards = ''
    for x in sorted(M, key=lambda x: (x['old'], x['lo'] is None, x['n'].lower())):
        tel = f'<br><a href="tel:+1{x["phone"].replace("-", "")}">{x["phone"]}</a>' if x['phone'] else ''
        cards += f'<li class="box" data-s="{state(x)}" data-p="{x["lo"] or ""}" data-n="{e(x["n"].lower())}"><h3>{e(x["n"])}</h3><p class="price">{money(x)}</p><p>{e(x["place"]) or "Location not confirmed"}{tel}</p><p>{e(x["d"])}</p><p class="note">{e(x["note"])}{" Phone and website date to 2007; confirm before relying on them." if x["old"] else ""}</p>{ext(x["web"], "Website", "btn") if x["web"] else ""} {src(*MS[x["s"]])} {" ".join(src(*m) for m in x["more"])}</li>'
    priced = sum(1 for x in M if x['lo'])
    page('manufacturers.html', 'Roping Saddle Makers Directory and Prices',
      f'Directory of {len(M)} roping saddle makers, brands and shops with published new-saddle prices, phone numbers, locations and a source for each.',
      f'''<h1>Saddle makers directory</h1><p>{len(M)} makers, brands and shops. {priced} with a published price. Prices are for new saddles as published and change with options; ask for a quote.</p>
<div class="row"><input id="mq" type="search" placeholder="Search name or town" aria-label="Search makers"><select id="ms" aria-label="State"><option value="">All states</option>{"".join(f"<option>{v}</option>" for v in sorted({state(x) for x in M} - {""}))}</select>
<select id="mo" aria-label="Sort"><option value="">Priced first, A to Z</option><option value="lo">Price: low to high</option><option value="hi">Price: high to low</option></select><label><input id="mp" type="checkbox"> Published price only</label></div>
<p id="mc" role="status"></p><ul id="dir" class="grid">{cards}</ul>''',
      '''<script>var L=document.getElementById('dir'),O=[].slice.call(L.children),$=function(i){return document.getElementById(i)};
function run(){var w=$('mq').value.toLowerCase().trim(),st=$('ms').value,o=$('mo').value,n=0;var a=O.slice();if(o)a.sort(function(x,y){var p=x.dataset.p,q=y.dataset.p;if(!p||!q)return !p-!q;return o=='lo'?p-q:q-p});a.forEach(function(li){var ok=(!w||li.textContent.toLowerCase().indexOf(w)>-1)&&(!st||li.dataset.s==st)&&(!$('mp').checked||li.dataset.p);li.hidden=!ok;if(ok)n++;L.appendChild(li)});$('mc').textContent=n+' shown'}
['mq','ms','mo','mp'].forEach(function(i){$(i).oninput=run});run();</script>''')

    rows = [
      ('Cactus Relentless Rough-Out (NRS CS-TBR013)', '$4,549', '14, 14.5, 15"', 'Lewis', '3.5"', '6.5" wide x 7.5" high', 'D-cut', (NRS_CACTUS, 'NRS')),
      ('Cactus Team Roper', '$4,115', None, None, None, None, None, (CACTUS, 'Cactus')),
      ('Cactus Relentless Team Roper', '$4,255', None, None, None, None, None, (CACTUS, 'Cactus')),
      ('Martin Custom Team Roper 15" (15419), sold out', '$5,025', '15"', None, None, None, None, (MARTIN, 'Martin')),
      ]
    heads = ['Saddle', 'Price', 'Seat', 'Tree', 'Cantle', 'Gullet', 'Skirt', 'Source']
    trs = ''
    for r in rows:
        cells = ''.join(f'<td data-l="{h}">{e(v) if v else "<i>Not checked</i>"}</td>' for h, v in zip(heads[1:7], r[1:7]))
        trs += f'<tr><th>{e(r[0])}</th>{cells}<td data-l="Source">{ext(*r[7])}</td></tr>'
    page('compare.html', 'Compare Team Roping Saddles: Specs and Prices',
      'Side by side prices, seat sizes and published specs for new Cactus and Martin team roping saddles, with a source on every line.',
      f'''<h1>Compare saddles</h1><p>"Not checked" means the detail was not on the page reviewed. Ask the seller.</p>
<table><thead><tr>{"".join(f"<th>{h}</th>" for h in heads)}</tr></thead><tbody>{trs}</tbody></table>''')

    page('fit-guide.html', 'Roping Saddle Fit and Selection Guide',
      'How to fit a team roping saddle: tree strength, bar angle, gullet width, seat size, balance and the warning signs of a saddle that hurts.',
      f'''<h1>Fit and selection guide</h1>
<h2>Tree</h2><p>Trainer and saddle maker advice from Dale Martin: for roping, strength and fit matter most, and fit is set mainly by bar angle and bottom bar spread. Spec sheets often leave these out. {src(DMARTIN, "Team Roping Journal")}</p>
<h2>Balance and position</h2><p>On level ground the saddle should sit straight, not tipped uphill or downhill. Set it at the withers and slide it back to the spot behind the shoulder blade. {src(DMARTIN, "Team Roping Journal")}</p>
<h2>Gullet</h2><p>Martin gives 6½ inches (Quarter Horse) as the fit for an average horse and 6¾ to 7 inches for wide-backed horses. Too wide and the back of the saddle kicks up. {src(DMARTIN, "Team Roping Journal")}</p>
<h2>Seat size</h2><p>Western seats are measured from just behind the horn to the top of the cantle. {src(USU, "Utah State University Extension")} {src(WH, "Western Horseman")}</p>
<p>Martin says most ropers buy too big, which slows them getting to the front of the saddle. {src(DMARTIN, "Team Roping Journal")}</p>
<h2>Warning signs</h2><ul class="list"><li>Dry spots after unsaddling, white hair on the withers, friction rubs</li><li>Ducking or dropping the shoulder, or not wanting to stop when heeling</li>
<li>Pinned ears or tail switching when brushed or cinched; bucking or refusing to pull</li></ul>
<p>Have a veterinarian check back pain; not every cause is tack. {src(DMARTIN, "Team Roping Journal")}</p>''')

    vids = [('keECOUdqMyM', 'Proper Saddle Fit With Tyler Magnus', 'How a roping saddle should fit.'),
            ('0fer3WHeQbA', 'Team Roping 2', 'Clint Peverley on saddling and cinch adjustment for team roping.')]
    v = ''.join(f'<div class="box"><h3>{e(t)}</h3><p>{e(d)}</p>{ext("https://www.youtube.com/watch?v=" + i, "Watch on YouTube", "btn")}</div>' for i, t, d in vids)
    page('videos.html', 'Roping Saddle Videos: Fit and Saddling Help',
      'Videos on roping saddle fit and saddling for team ropers, including Tyler Magnus, Clint Peverley and saddle fit points from Trevor Brazile.',
      f'''<h1>Videos</h1><div class="grid">{v}<div class="box"><h3>Trevor Brazile: saddle fit on each horse</h3><p>A Team Roping Journal feature on his tree and pad approach.</p>{ext(BRAZILE, "Open at Team Roping Journal", "btn")}</div></div>''')

    body = ''
    for cat, items in QA.items():
        body += f'<div class="cat"><h2>{cat}</h2>' + ''.join(f'<details id="{slug(q)}"><summary>{e(q)}</summary><p>{e(a)}</p>{src(*S[s]) if s else ""}</details>' for q, a, s in items) + '</div>'
    page('questions.html', f'{total} Team Roping Saddle Questions and Answers',
      'Search answers on roping saddle history, types, trees, rigging, horn wraps, stirrups, pads, cinches, fit, safety and care, with sources.',
      f'''<h1>{total} saddle questions</h1><label for="q">Search the answers</label><input id="q" type="search" placeholder="wrap, stirrup, tree…"><p id="count" role="status"></p><div id="qa">{body}</div><p id="none" hidden>No answer for that yet. Try one word, such as "wrap".</p>''',
      "<script>var i=document.getElementById('q');i.oninput=function(){var w=i.value.toLowerCase().split(/\\s+/).filter(Boolean),n=0;document.querySelectorAll('#qa details').forEach(function(d){var t=d.textContent.toLowerCase(),ok=w.every(function(x){return t.indexOf(x)>-1});d.hidden=!ok;if(ok)n++});document.querySelectorAll('.cat').forEach(function(c){c.hidden=!c.querySelector('details:not([hidden])')});document.getElementById('none').hidden=n>0;document.getElementById('count').textContent=w.length?n+' found':''}</script>")

    places = [dict(n=x['n'], t=money(x), a=x['place'], p=x['phone'], z=x['z'], u=x['web'], s=MS[x['s']], d=x['note']) for x in M if x['z']]
    li = ''
    for p in places:
        tel = f' · <a href="tel:{p["p"]}">{p["p"]}</a>' if p['p'] else ''
        li += f'<li class="box" data-z="{p["z"]}"><h3>{e(p["n"])}</h3><p class="tag">{p["t"]} <b class="dist"></b></p><p>{e(p["a"])}{tel}</p><p>{e(p["d"])}</p>{ext(p["u"], "Website", "btn") if p["u"] else ""} {src(*p["s"])}</li>'
    page('near-me.html', 'Roping Saddle Dealers and Saddle Shops Near Me',
      'Enter a ZIP code or share your location to sort roping saddle makers, brands and saddle shops by distance, with published prices and phones.',
      f'''<h1>Near me</h1><form id="f"><label for="z">Your ZIP code</label><div class="row"><input id="z" inputmode="numeric" maxlength="5" autocomplete="postal-code" placeholder="85390"><button class="btn">Search</button><button type="button" class="btn ghost" id="geo">Use my location</button></div></form>
<p id="msg" role="status">{len(places)} makers and shops with a known town.</p><ul id="places" class="grid">{li}</ul>
<p class="note">Distances are straight-line estimates between ZIP code centers, not driving miles.</p>''',
      '''<script src="js/zips.js"></script><script>
var msg=document.getElementById('msg'),list=document.getElementById('places');
function miles(a,b){var r=Math.PI/180,x=Math.sin((b[0]-a[0])*r/2),y=Math.sin((b[1]-a[1])*r/2),h=x*x+Math.cos(a[0]*r)*Math.cos(b[0]*r)*y*y;return 7918*Math.asin(Math.sqrt(h))}
function sort(here,label){var items=[].slice.call(list.children);items.forEach(function(li){li.d=miles(here,ZIPS[li.dataset.z]);li.querySelector('.dist').textContent='· '+(li.d<1?'under 1':'about '+Math.round(li.d))+' mi'});items.sort(function(a,b){return a.d-b.d}).forEach(function(li){list.appendChild(li)});msg.textContent='Sorted by distance from '+label+'.'}
document.getElementById('f').onsubmit=function(ev){ev.preventDefault();var z=document.getElementById('z').value.trim();if(window.ZIPS&&ZIPS[z])sort(ZIPS[z],'ZIP '+z);else msg.textContent='That ZIP code was not found. Enter 5 digits.'};
document.getElementById('geo').onclick=function(){if(!navigator.geolocation){msg.textContent='Location is not available. Enter a ZIP code.';return}msg.textContent='Finding your location…';navigator.geolocation.getCurrentPosition(function(p){sort([p.coords.latitude,p.coords.longitude],'your location')},function(){msg.textContent='Location was not shared. Enter a ZIP code.'},{timeout:10000})};
</script>''')

    page('404.html', 'Page Not Found | TeamRopingSaddles', 'That page is not on TeamRopingSaddles.com.',
      '<h1>Page not found</h1><p>That address is not on this site.</p><p><a class="btn" href="index.html">Home</a> <a class="btn" href="questions.html">Questions &amp; Answers</a></p>')

    open(os.path.join(ROOT, 'styles.css'), 'w').write(CSS)
    urls = ''.join(f'<url><loc>{BASE}/{"" if n == "index.html" else n[:-5]}</loc></url>' for n, _, _ in PAGES)
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    open(os.path.join(ROOT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n')
    for n, t, d in PAGES:
        print(f'{n:22} title {len(t):2}  desc {len(d):3}')

CSS = '''@font-face{font-family:Bebas;src:url(fonts/bebas.woff2) format("woff2");font-display:swap}
:root{--char:#232323;--brown:#7a4a2a;--ivory:#f6f0e3;--red:#b3121d}
*{box-sizing:border-box}body{margin:0;background:var(--ivory);color:var(--char);font:17px/1.55 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
img{max-width:100%;height:auto;display:block}a{color:var(--red)}
h1,h2,h3,.brand,.marks a,nav a,.btn{font-family:Bebas,Impact,sans-serif;font-weight:400;letter-spacing:.03em;line-height:1.1}
h1{font-size:2.6rem;margin:.6em 0 .3em}h2{font-size:1.9rem;margin:1.4em 0 .4em;border-bottom:3px solid var(--brown)}h3{font-size:1.45rem;margin:.2em 0}
header{background:var(--char);display:flex;flex-wrap:wrap;align-items:center;gap:10px;padding:10px 16px;border-bottom:4px solid var(--red)}
.brand{color:var(--ivory);text-decoration:none;font-size:1.7rem;margin-right:auto}.brand b{color:#e4535c;font-weight:400}
.btn{display:inline-block;background:var(--red);color:#fff;border:2px solid var(--red);border-radius:3px;padding:9px 16px 7px;font-size:1.15rem;text-decoration:none;cursor:pointer;margin:3px 0}
.btn.ghost{background:transparent;color:var(--brown);border-color:var(--brown)}
.menu{background:none;border:1px solid var(--ivory);color:var(--ivory);border-radius:3px;padding:8px 12px;font:inherit;cursor:pointer}
nav{display:none;width:100%}nav.open{display:grid;grid-template-columns:1fr 1fr}nav a{color:var(--ivory);text-decoration:none;font-size:1.25rem;padding:10px 6px}nav a[aria-current]{color:#e4535c}
main{max-width:1100px;margin:0 auto;padding:0 16px 40px}
.hero{position:relative;margin:0 -16px;background:var(--char);color:var(--ivory)}.hero img{width:100%;height:420px;object-fit:contain;background:#fff}
.hero div{padding:16px 20px}.hero h1{font-size:3.2rem;margin:0}.hero .btn.ghost{color:var(--ivory);border-color:var(--ivory)}
.grid{display:grid;gap:16px;padding:0;list-style:none;grid-template-columns:repeat(auto-fit,minmax(min(100%,270px),1fr))}
.grid.four{grid-template-columns:repeat(2,1fr);gap:10px}
.card{background:#fff;border-bottom:4px solid var(--brown);color:var(--char);text-decoration:none}.card img{width:100%;aspect-ratio:4/5;object-fit:cover}.card span{display:block;padding:8px 12px}.card p{margin:.2em 0;font-size:.92rem}
.lead{width:100%;max-width:420px;max-height:420px;object-fit:cover}img[src$="stirrup.webp"],img[src$="pads.webp"],img[src$="history.webp"]{object-fit:contain!important;background:#fff}.lead[src$="horn.webp"]{object-position:top}.card:not(:has(img)){background:var(--char);color:var(--ivory);display:flex;align-items:center;justify-content:center;text-align:center;min-height:96px}footer h2{font-size:1.3rem;border:0;margin:18px 0 4px;color:inherit}footer .net{display:flex;flex-wrap:wrap;justify-content:center;gap:4px 18px}footer .net a{padding:8px 0}.qa{background:#fff;border-left:4px solid var(--brown);padding:10px 14px;margin:10px 0}.qa p{margin:.3em 0}
.box,.listing{background:#fff;border-top:4px solid var(--brown);padding:14px;min-width:0}
.listing .big{width:100%;aspect-ratio:4/5;object-fit:cover}.thumbs{display:grid;grid-template-columns:repeat(6,1fr);gap:4px;margin-top:4px}.thumbs button{border:0;padding:0;background:none;cursor:pointer}.thumbs img{aspect-ratio:1;object-fit:cover;width:100%}
select{font:inherit;padding:11px;border:2px solid var(--brown);border-radius:3px;background:#fff}[hidden]{display:none!important}#mp{width:auto}.price{font:1.8rem Bebas,Impact,sans-serif;color:var(--red);margin:0}
.marks{display:flex;flex-wrap:wrap;gap:10px}.marks a{background:var(--char);color:var(--ivory);padding:14px 18px 10px;font-size:1.4rem;text-decoration:none}
.src{display:inline-block;font-size:.8rem;color:#6b5a4c}.note{font-size:.92rem;border-left:4px solid var(--brown);padding-left:10px}.tag{color:var(--brown);margin:0;font-weight:600}
input{font:inherit;padding:11px;border:2px solid var(--brown);border-radius:3px;min-width:0;width:100%;max-width:420px;background:#fff}.row{display:flex;flex-wrap:wrap;gap:8px;align-items:center}.row input{width:150px}label{display:block;font-weight:600}
details{background:#fff;margin:8px 0;padding:12px 14px;border-left:4px solid var(--red)}summary{cursor:pointer;font-weight:600}
table,tbody,tr,th,td{display:block;text-align:left}thead{display:none}tr{background:#fff;margin:12px 0;padding:10px;border-top:4px solid var(--brown)}td{display:flex;justify-content:space-between;gap:12px;padding:3px 0}td:before{content:attr(data-l);font-weight:600}
@media(min-width:900px){.hero{display:grid;grid-template-columns:1fr 1fr;margin:0 -16px}.hero img{order:2;height:520px}.hero div{position:static;align-self:center;padding:24px 32px}.grid.learn{grid-template-columns:repeat(4,1fr)}}
footer{background:var(--char);color:var(--ivory);padding:18px 16px;font-size:.9rem;text-align:center}footer a{color:#f08a90}
@media(min-width:900px){.menu{display:none}nav{display:flex;gap:18px;width:100%}.grid.four{grid-template-columns:repeat(4,1fr);gap:16px}.grid.two{grid-template-columns:1fr 1fr}
table{display:table;width:100%;border-collapse:collapse;background:#fff;font-size:.88rem}thead{display:table-header-group}tbody{display:table-row-group}tr{display:table-row}th,td{display:table-cell;padding:9px 7px;border-bottom:1px solid #ddd3c0;vertical-align:top}td:before{content:none}thead th{background:var(--char);color:var(--ivory)}}
'''

if __name__ == '__main__':
    build()
