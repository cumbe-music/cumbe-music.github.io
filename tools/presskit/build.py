import sys, os, asyncio, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import C
from playwright.async_api import async_playwright
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'public'))
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')
os.makedirs(OUT, exist_ok=True)
members = [('Peter Schwarz','peter','center 25%'),('Silvia Sánchez','silvia','center top'),('Felipe Duarte','felipe_duarte','center top'),
           ('Mauricio Prieto','mauricio','center top'),('Federico Hernández','federico','center top'),('Felipe Triana','felipe_triana','center 15%')]
e = html.escape

CSS = f"""
@font-face {{ font-family:'MA'; font-weight:700; src:url('file://{R}/fonts/montserrat-alternates-latin-700-normal.woff2'); }}
@font-face {{ font-family:'MA'; font-weight:900; src:url('file://{R}/fonts/montserrat-alternates-latin-900-normal.woff2'); }}
@font-face {{ font-family:'In'; font-weight:300; src:url('file://{R}/fonts/inter-latin-300-normal.woff2'); }}
@font-face {{ font-family:'In'; font-weight:400; src:url('file://{R}/fonts/inter-latin-400-normal.woff2'); }}
@font-face {{ font-family:'In'; font-weight:600; src:url('file://{R}/fonts/inter-latin-600-normal.woff2'); }}
@page {{ size:A4; margin:0; }}
* {{ box-sizing:border-box; margin:0; padding:0; }}
:root {{ --verde:#C3F88C; --azul:#002D42; --dark:#001a28; --naranja:#D96518; }}
body {{ font-family:'In'; color:#fff; background:var(--dark); -webkit-print-color-adjust:exact; print-color-adjust:exact; }}
.page {{ width:210mm; height:297mm; position:relative; overflow:hidden; page-break-after:always; background:var(--dark); padding:18mm 18mm 16mm; }}
.page:last-child {{ page-break-after:auto; }}
h2 {{ font-family:'MA'; font-weight:700; color:var(--verde); font-size:22pt; line-height:1.15; }}
h2::after {{ content:''; display:block; width:12mm; height:1mm; background:var(--naranja); border-radius:1mm; margin-top:4mm; }}
h3 {{ font-family:'MA'; font-weight:700; color:var(--verde); font-size:12pt; margin-bottom:3mm; }}
.eyebrow {{ font-size:7.5pt; font-weight:600; letter-spacing:.22em; text-transform:uppercase; color:var(--naranja); margin-bottom:3mm; }}
p {{ font-weight:300; font-size:10.5pt; line-height:1.65; color:rgba(255,255,255,.88); }}
.foot {{ position:absolute; left:18mm; right:18mm; bottom:9mm; display:flex; justify-content:space-between; font-size:7.5pt; color:rgba(255,255,255,.4); letter-spacing:.06em; }}
.foot b {{ font-family:'MA'; color:var(--verde); letter-spacing:.15em; font-weight:900; }}

/* Portada */
.cover {{ padding:0; }}
.cover .photo {{ position:absolute; inset:0 0 auto 0; height:205mm; background:url('file://{R}/images/band/band.jpeg') center 45%/cover; }}
.cover .photo::after {{ content:''; position:absolute; inset:0; background:linear-gradient(180deg, rgba(0,26,40,.15) 0%, rgba(0,26,40,0) 45%, rgba(0,26,40,.85) 85%, var(--dark) 100%); }}
.cover .txt {{ position:absolute; left:18mm; right:18mm; bottom:24mm; }}
.cover .kit {{ display:inline-block; border:1.2px solid rgba(255,255,255,.4); border-radius:20mm; padding:1.6mm 5mm; font-size:8pt; letter-spacing:.2em; text-transform:uppercase; color:rgba(255,255,255,.8); margin-bottom:8mm; }}
.cover h1 {{ font-family:'MA'; font-weight:900; color:var(--verde); font-size:74pt; letter-spacing:.06em; line-height:.9; }}
.cover .tag {{ font-size:13pt; font-weight:300; margin-top:6mm; color:#fff; }}

/* Bio */
.short {{ margin:7mm 0 8mm; padding:5mm 6mm; border-left:1.2mm solid var(--naranja); background:rgba(195,248,140,.05); border-radius:0 3mm 3mm 0; }}
.short p {{ font-size:11pt; color:#fff; }}
.cols {{ display:grid; grid-template-columns: 1fr 58mm; gap:9mm; }}
.long p + p {{ margin-top:3.5mm; }}
.facts {{ background:rgba(255,255,255,.04); border:1px solid rgba(195,248,140,.18); border-radius:4mm; padding:6mm; align-self:start; }}
.facts dt {{ font-size:7pt; letter-spacing:.16em; text-transform:uppercase; color:var(--naranja); font-weight:600; }}
.facts dd {{ font-size:9.5pt; font-weight:400; margin:1mm 0 4.5mm; color:#fff; line-height:1.45; }}
.facts dd:last-child {{ margin-bottom:0; }}
.instr {{ margin-top:10mm; }}
.instr .row {{ display:grid; grid-template-columns:repeat(3,1fr); gap:3.5mm; }}
.instr .i {{ border:1px solid rgba(195,248,140,.18); border-left:1mm solid var(--naranja); border-radius:2.5mm; padding:3.6mm 4mm; background:rgba(255,255,255,.03); }}
.instr .n {{ font-family:'MA'; font-weight:700; font-size:10pt; color:var(--verde); }}
.instr .r {{ font-size:8.6pt; font-weight:300; color:rgba(255,255,255,.75); margin-top:1mm; }}

/* Integrantes */
.grid {{ display:grid; grid-template-columns:repeat(3,1fr); gap:5mm; margin:8mm 0 3mm; }}
.m {{ background:rgba(255,255,255,.04); border:1px solid rgba(195,248,140,.14); border-radius:4mm; padding:6mm 3mm 5mm; text-align:center; }}
.m .ph {{ width:30mm; height:30mm; border-radius:50%; margin:0 auto 4mm; background-size:cover; border:.6mm solid rgba(195,248,140,.35); }}
.m .role {{ font-size:7pt; letter-spacing:.14em; text-transform:uppercase; color:var(--naranja); font-weight:600; }}
.m .name {{ font-family:'MA'; font-weight:700; color:var(--verde); font-size:11pt; margin-top:1.5mm; }}
.note {{ font-size:8.5pt; color:rgba(255,255,255,.5); font-style:italic; }}
.played {{ margin-top:10mm; }}
.played h2 {{ font-size:18pt; margin-bottom:6mm; }}
.ev {{ display:grid; grid-template-columns: 20mm 1fr; gap:4mm; padding:3.2mm 0; border-bottom:1px solid rgba(255,255,255,.08); }}
.ev .d {{ font-size:8pt; color:var(--naranja); font-weight:600; letter-spacing:.08em; text-transform:uppercase; padding-top:.6mm; }}
.ev .v {{ font-family:'MA'; font-weight:700; font-size:10.5pt; color:#fff; }}
.ev .w {{ font-size:8.8pt; font-weight:300; color:rgba(255,255,255,.65); margin-top:.5mm; }}

/* Rider */
.rnote {{ margin:5mm 0 7mm; font-size:9.5pt; }}
table {{ width:100%; border-collapse:collapse; font-size:9pt; }}
th {{ text-align:left; font-size:7pt; letter-spacing:.14em; text-transform:uppercase; color:var(--naranja); font-weight:600; padding:0 2mm 2mm; border-bottom:1px solid rgba(195,248,140,.3); }}
td {{ padding:2.4mm 2mm; border-bottom:1px solid rgba(255,255,255,.08); color:rgba(255,255,255,.9); font-weight:300; }}
td:first-child {{ color:var(--verde); font-weight:600; width:8mm; }}
td:nth-child(2) {{ font-weight:600; color:#fff; }}
.rcols {{ display:grid; grid-template-columns: 1fr 1fr; gap:9mm; margin-top:8mm; }}
ul.needs {{ list-style:none; }}
ul.needs li {{ font-size:9pt; font-weight:300; line-height:1.5; padding:1.6mm 0 1.6mm 5mm; position:relative; color:rgba(255,255,255,.9); }}
ul.needs li::before {{ content:''; position:absolute; left:0; top:3.6mm; width:1.6mm; height:1.6mm; border-radius:50%; background:var(--verde); }}
.contact {{ position:absolute; left:18mm; right:18mm; bottom:20mm; background:var(--verde); color:var(--azul); border-radius:4mm; padding:6mm 7mm; display:flex; justify-content:space-between; align-items:center; }}
.contact .t {{ font-family:'MA'; font-weight:900; font-size:15pt; }}
.contact .c {{ font-size:9.5pt; font-weight:600; text-align:right; line-height:1.6; }}
"""

def plot_svg(c):
    p = c['plot']
    def box(x,y,w,label,num):
        return f'<rect x="{x}" y="{y}" width="{w}" height="22" rx="5" fill="rgba(195,248,140,0.08)" stroke="rgba(195,248,140,0.55)"/><text x="{x+w/2}" y="{y+14.5}" text-anchor="middle" font-family="In" font-size="6.6" fill="#fff">{e(label)}</text><circle cx="{x+w-2}" cy="{y}" r="5.5" fill="#D96518"/><text x="{x+w-2}" y="{y+2.6}" text-anchor="middle" font-family="In" font-weight="600" font-size="6.5" fill="#fff">{num}</text>'
    s = '<svg viewBox="0 0 230 150" width="100%" xmlns="http://www.w3.org/2000/svg">'
    s += '<rect x="1" y="1" width="228" height="122" rx="6" fill="rgba(255,255,255,0.03)" stroke="rgba(255,255,255,0.18)" stroke-dasharray="3 3"/>'
    s += box(6,20,68,p['alegre'],3)+box(81,20,68,p['tambora'],'5·7')+box(156,20,68,p['llamador'],4)
    s += box(6,75,68,p['hembra'],1)+box(81,75,68,p['voz'],6)+box(156,75,68,p['macho'],2)
    s += f'<text x="115" y="142" text-anchor="middle" font-family="In" font-weight="600" font-size="7" letter-spacing="2" fill="rgba(255,255,255,0.45)">▼ {e(c["front"].upper())} ▼</text></svg>'
    return s

def page_html(c):
    foot = lambda n: f'<div class="foot"><b>CUMBÉ</b><span>{e(c["kit"])} {c["year"]} · cumbe-music.github.io</span><span>{n}/4</span></div>'
    cover = f'''<section class="page cover"><div class="photo"></div><div class="txt">
      <div class="kit">{e(c["kit"])} {c["year"]}</div>
      <div class="eyebrow">{e(c["eyebrow"])}</div>
      <h1>CUMBÉ</h1><div class="tag">{e(c["tagline"])}</div></div></section>'''
    instr = ''.join(f'<div class="i"><div class="n">{e(a)}</div><div class="r">{e(b)}</div></div>' for a,b in c['instr'])
    facts = ''.join(f'<dt>{e(a)}</dt><dd>{e(b)}</dd>' for a,b in c['facts'])
    bio = f'''<section class="page"><div class="eyebrow">{e(c["h_short"])}</div><h2>{e(c["h_about"])}</h2>
      <div class="short"><p>{e(c["short"])}</p></div>
      <div class="cols"><div class="long">{''.join(f"<p>{e(x)}</p>" for x in c["long"])}</div>
      <dl class="facts"><h3>{e(c["h_facts"])}</h3>{facts}</dl></div>
      <div class="instr"><h3>{e(c["h_instr"])}</h3><div class="row">{instr}</div></div>{foot(2)}</section>'''
    ms = ''.join(f'<div class="m"><div class="ph" style="background-image:url(\'file://{R}/images/members/{f}.jpeg\');background-position:{pos}"></div><div class="role">{e(c["roles"][i])}</div><div class="name">{e(n)}</div></div>' for i,(n,f,pos) in enumerate(members))
    evs = ''.join(f'<div class="ev"><div class="d">{e(d)}</div><div><div class="v">{e(v)}</div><div class="w">{e(w)}</div></div></div>' for v,w,d in c['past'])
    lineup = f'''<section class="page"><div class="eyebrow">CUMBÉ</div><h2>{e(c["h_lineup"])}</h2>
      <div class="grid">{ms}</div><div class="note">{e(c["lineup_note"])}</div>
      <div class="played"><h2>{e(c["h_played"])}</h2>{evs}</div>{foot(3)}</section>'''
    rows = ''.join(f'<tr><td>{i+1}</td><td>{e(a)}</td><td>{e(b)}</td><td>{e(d)}</td></tr>' for i,(a,b,d) in enumerate(c['inputs']))
    needs = ''.join(f'<li>{e(x)}</li>' for x in c['needs'])
    rider = f'''<section class="page"><div class="eyebrow">Booking</div><h2>{e(c["h_rider"])}</h2>
      <p class="rnote">{e(c["rider_note"])}</p>
      <h3>{e(c["h_inputs"])}</h3><table><tr>{''.join(f"<th>{e(x)}</th>" for x in c["cols"])}</tr>{rows}</table>
      <div class="rcols"><div><h3>{e(c["h_needs"])}</h3><ul class="needs">{needs}</ul></div>
      <div><h3>{e(c["h_plot"])}</h3>{plot_svg(c)}</div></div>
      <div class="contact"><div class="t">{e(c["h_contact"])}</div><div class="c">cumbe.berlin@proton.me · +49 173 2677903<br>instagram.com/cumbe_music · cumbe-music.github.io</div></div>
      {foot(4)}</section>'''
    return f'<!DOCTYPE html><html lang="{c["lang"]}"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{cover}{bio}{lineup}{rider}</body></html>'

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome') if os.path.exists('/usr/bin/google-chrome') else await p.chromium.launch()
        pg = await b.new_page()
        for l, c in C.items():
            path = f'{OUT}/presskit-{l}.html'
            open(path,'w').write(page_html(c))
            await pg.goto('file://' + path); await pg.wait_for_timeout(600)
            await pg.pdf(path=f'{OUT}/CUMBE-presskit-{l}.pdf', format='A4', print_background=True, prefer_css_page_size=True)
        await b.close()
asyncio.run(main())
print('ok')
