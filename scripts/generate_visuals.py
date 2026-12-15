"""Regenerate the static SVG profile graphics using documented AEI snapshot values.
No network access or third-party Python dependencies required.
"""
from pathlib import Path
from html import escape
import math

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
ASSETS.mkdir(exist_ok=True)
# Source: AEI docs/powerbi_production_performance.md, Jan-Aug 2026 gas ranking.
GAS = [3683980.1, 2417039.7, 1992941.8, 1048968.6, 884489.0, 482952.7, 453725.2, 429507.6, 391564.5, 388682.9]
THEMES = {'dark': ('#0D1117','#111D30','#273954','#E7EEF8','#A3B5CE','#7DD3FC','#A5B4FC'), 'light': ('#F0F5FC','#E6EEF9','#CCD9EC','#14253F','#506582','#0369A1','#4F46A5')}

def txt(x,y,s,size=16,color='#fff',weight=400,extra=''):
    return f'<text x="{x}" y="{y}" fill="{color}" font-family="Arial, Helvetica, sans-serif" font-size="{size}" font-weight="{weight}" {extra}>{escape(s)}</text>'

def frame(w,h,title,desc,body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>{body}</svg>'

for mode,(bg,panel,line,fg,muted,cyan,indigo) in THEMES.items():
    b=[f'<defs><linearGradient id="sky" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{bg}"/><stop offset="1" stop-color="{panel}"/></linearGradient><pattern id="grid" width="25" height="25" patternUnits="userSpaceOnUse"><path d="M25 0H0V25" fill="none" stroke="{line}" stroke-width="1" opacity=".42"/></pattern><linearGradient id="bars" x1="0" y1="1" x2="0" y2="0"><stop stop-color="{indigo}"/><stop offset="1" stop-color="{cyan}"/></linearGradient></defs>',f'<rect x="1" y="1" width="998" height="298" rx="18" fill="url(#sky)" stroke="{line}"/>', '<rect x="1" y="1" width="998" height="298" rx="18" fill="url(#grid)"/>']
    # Abstract Rocky Mountain silhouettes, deliberately not a geographic map.
    b.append(f'<path d="M2 271L62 230 97 248 145 203 187 245 237 211 278 251 342 221 400 269 449 241 496 271 550 239 604 276 674 239 727 271 784 238 841 267 907 227 998 271V280Q998 298 980 298H20Q2 298 2 280Z" fill="{line}" opacity=".65"/>')
    b.append(f'<path d="M2 282L86 268 127 282 180 254 235 281 295 268 363 282 414 260 473 280 544 259 605 281 658 266 722 283 801 257 864 280 924 264 998 283V280Q998 298 980 298H20Q2 298 2 280Z" fill="{panel}"/>')
    b += [f'<circle cx="43" cy="39" r="4" fill="{cyan}"/>',txt(56,44,'PERSONAL PORTFOLIO  /  YYC',13,cyan,700,'letter-spacing="2"'),txt(40,110,'Tausif Mustafa',48,fg,700,'letter-spacing="-1.5"'),txt(42,148,'COMPUTER SCIENCE  /  DATA ANALYTICS',18,indigo,700,'letter-spacing="1.5"'),txt(42,180,'University of Calgary · Science Co-op',19,muted),f'<path d="M42 201H493" stroke="{line}"/>',txt(42,226,'Exploring data. Building software.',18,fg)]
    # Actual top ten reported gas volumes, normalized to the highest.
    b += [f'<rect x="594" y="36" width="365" height="218" rx="12" fill="{bg}" fill-opacity=".91" stroke="{line}"/>',txt(615,64,'DATA / ALBERTA ENERGY INTELLIGENCE',11,cyan,700,'letter-spacing="1"'),txt(615,85,'Top 10 reporting operators by gas volume',14,fg,600),txt(615,105,'Jan–Aug 2026 · ranked, normalized to max',11,muted)]
    for i,value in enumerate(GAS):
        x=619+i*32; h=value/GAS[0]*99
        b.append(f'<rect x="{x}" y="{218-h:.2f}" width="22" height="{h:.2f}" rx="3" fill="url(#bars)"/>')
    b += [f'<path d="M615 218H939" stroke="{line}"/>',txt(619,235,'1',10,muted),txt(919,235,'10',10,muted),txt(42,284,'CALGARY, AB  /  CANADA',10,muted,700,'letter-spacing="1.8"'),txt(958,284,'SOURCE: AER ST60 · PROJECT SNAPSHOT',10,muted,400,'text-anchor="end"')]
    (ASSETS/f'banner-{mode}.svg').write_text(frame(1000,300,'Tausif Mustafa — Computer Science / Data Analytics','Mountain-inspired banner with bars proportional to the ten highest reported gas volumes by operator for Jan–Aug 2026 in Alberta Energy Intelligence. Not all Alberta production.', ''.join(b)),encoding='utf-8')
    c=[]
    metrics=[('371,244','ACCEPTED RECORDS','Battery-month observations',cyan),('44','REPORTING MONTHS','Jan 2023 – Aug 2026',indigo),('13,104','BATTERY CODES','Distinct reporting identifiers',cyan)]
    for i,(value,label,sub,accent) in enumerate(metrics):
        x=1+i*337
        c += [f'<rect x="{x}" y="1" width="324" height="150" rx="13" fill="{bg}" stroke="{line}"/>',f'<rect x="{x+19}" y="21" width="4" height="18" rx="2" fill="{accent}"/>',txt(x+32,35,label,13,muted,700,'letter-spacing="1"'),txt(x+20,91,value,43,accent,700),txt(x+21,122,sub,15,fg)]
    (ASSETS/f'metrics-{mode}.svg').write_text(frame(1000,152,'Alberta Energy Intelligence dataset snapshot','371,244 accepted battery-month records, 44 months from January 2023 through August 2026, 13,104 distinct reporting battery codes. Source: repository documentation.', ''.join(c)),encoding='utf-8')
