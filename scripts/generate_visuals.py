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
    # Banner: a stylized Calgary skyline in front of the Rockies.
    city, windows, ridge = ('#0A1423','#818CF8','#1B2C46') if mode == 'dark' else ('#A8BBD5','#F7FBFF','#C4D3E9')
    b = [f'<defs><linearGradient id="sky" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{bg}"/><stop offset="1" stop-color="{panel}"/></linearGradient><pattern id="grid" width="25" height="25" patternUnits="userSpaceOnUse"><path d="M25 0H0V25" fill="none" stroke="{line}" stroke-width="1" opacity=".42"/></pattern><linearGradient id="bars" x1="0" y1="1" x2="0" y2="0"><stop stop-color="{indigo}"/><stop offset="1" stop-color="{cyan}"/></linearGradient><clipPath id="bounds"><rect x="1" y="1" width="998" height="348" rx="18"/></clipPath></defs>',
         '<g clip-path="url(#bounds)">',
         '<rect x="1" y="1" width="998" height="348" fill="url(#sky)"/>',
         '<rect x="1" y="1" width="998" height="348" fill="url(#grid)"/>']
    # Abstract mountain silhouettes, not a geographic map.
    b += [f'<path d="M0 301L61 269 107 292 169 246 224 286 277 255 322 280 367 231 430 269 476 241 535 219 588 263 641 239 699 286 756 261 813 296 870 255 923 287 961 267 1000 291V350H0Z" fill="{line}" opacity=".65"/>',
          f'<path d="M0 320L65 295 120 313 183 281 235 309 302 287 360 315 426 285 487 310 548 273 607 308 669 288 724 318 797 292 861 320 928 294 1000 314V350H0Z" fill="{ridge}"/>',
          f'<path d="M0 337L72 322 137 334 204 311 275 332 347 319 422 337 492 310 565 332 645 318 720 336 795 315 870 337 938 323 1000 335V350H0Z" fill="{panel}"/>']
    # Buildings and windows: deterministic, deliberately illustrative.
    buildings = [(218,26,36),(248,25,49),(278,18,31),(300,30,65),
                 (335,24,42),(363,18,25),(385,31,51),(420,23,34),(447,27,61),
                 (479,18,28),(540,25,48),(569,29,69),(602,22,36),(629,28,56),
                 (661,19,30),(684,26,42),(714,19,25)]
    for i,(x,w,h) in enumerate(buildings):
        y=349-h
        b.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{city}"/>')
        for row in range(5,h-5,9):
            for col in range(5,w-5,9):
                if (i+row+col)%4 != 0:
                    b.append(f'<rect x="{x+col}" y="{y+row}" width="3.5" height="4.5" fill="{windows}" opacity=".72"/>')
    # Calgary Tower: distinctive observation deck and antenna.
    b.append(f'<g fill="{city}"><rect x="506" y="249" width="8" height="100"/><path d="M506 257L501 349H519L514 257Z"/><ellipse cx="510" cy="249" rx="16" ry="5"/><path d="M495 249L499 257Q510 262 521 257L525 249Z"/><ellipse cx="510" cy="247" rx="16" ry="3.5"/><rect x="508" y="234" width="4" height="13"/><rect x="509.3" y="222" width="1.4" height="14"/></g>')
    b.append(f'<path d="M498 251H522" stroke="{windows}" stroke-width="1.1" opacity=".65"/>')
    b.append('</g>')
    b.append(f'<rect x="1" y="1" width="998" height="348" rx="18" fill="none" stroke="{line}"/>')
    # No eyebrow text: name is the first and largest line.
    b += [txt(42,94,'Tausif Mustafa',53,fg,700,'letter-spacing="-1.5"'),
          txt(44,132,'COMPUTER SCIENCE  /  DATA ANALYTICS',18,indigo,700,'letter-spacing="1.5"'),
          txt(44,165,'University of Calgary · Science Co-op',19,muted),
          f'<path d="M44 185H503" stroke="{cyan}" stroke-opacity=".55"/>',
          txt(44,213,'Exploring data. Building software.',18,fg)]
    # Actual top ten reported gas volumes, normalized to the highest.
    b += [f'<rect x="594" y="33" width="365" height="218" rx="12" fill="{bg}" stroke="{line}"/>',
          txt(615,61,'DATA / ALBERTA ENERGY INTELLIGENCE',11,cyan,700,'letter-spacing="1"'),
          txt(615,82,'Top 10 reporting operators by gas volume',14,fg,600),
          txt(615,102,'Jan–Aug 2026 · ranked, normalized to max',11,muted)]
    for i,value in enumerate(GAS):
        x=619+i*32; h=value/GAS[0]*99
        b.append(f'<rect x="{x}" y="{215-h:.2f}" width="22" height="{h:.2f}" rx="3" fill="url(#bars)"/>')
    b += [f'<path d="M615 215H939" stroke="{line}"/>',txt(619,232,'1',10,muted),txt(919,232,'10',10,muted),
          txt(42,331,'CALGARY, AB  /  CANADA',10,muted,700,'letter-spacing="1.8"'),
          txt(958,331,'SOURCE: AER ST60 · PROJECT SNAPSHOT',10,muted,400,'text-anchor="end"')]
    (ASSETS/f'banner-{mode}.svg').write_text(frame(1000,350,'Tausif Mustafa — Computer Science / Data Analytics','Stylized Calgary skyline and Rocky Mountains with bars proportional to the ten highest reported gas volumes by operator for Jan–Aug 2026 in Alberta Energy Intelligence. Not all Alberta production.', ''.join(b)),encoding='utf-8')
    c=[]
    metrics=[('371,244','ACCEPTED RECORDS','Battery-month observations',cyan),('44','REPORTING MONTHS','Jan 2023 – Aug 2026',indigo),('13,104','BATTERY CODES','Distinct reporting identifiers',cyan)]
    for i,(value,label,sub,accent) in enumerate(metrics):
        x=1+i*337
        c += [f'<rect x="{x}" y="1" width="324" height="150" rx="13" fill="{bg}" stroke="{line}"/>',f'<rect x="{x+19}" y="21" width="4" height="18" rx="2" fill="{accent}"/>',txt(x+32,35,label,13,muted,700,'letter-spacing="1"'),txt(x+20,91,value,43,accent,700),txt(x+21,122,sub,15,fg)]
    (ASSETS/f'metrics-{mode}.svg').write_text(frame(1000,152,'Alberta Energy Intelligence dataset snapshot','371,244 accepted battery-month records, 44 months from January 2023 through August 2026, 13,104 distinct reporting battery codes. Source: repository documentation.', ''.join(c)),encoding='utf-8')
