import sys, re
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
fonts, fav, out = sys.argv[1], sys.argv[2], sys.argv[3]

def load(path, axes):
    f = TTFont(path)
    return instancer.instantiateVariableFont(f, {k: v for k, v in axes.items() if k in [a.axisTag for a in f['fvar'].axes]})

def run(font, text, size, x, y, track=0.0, anchor='middle'):
    """Lay out `text` as one SVG path (with pair kerning when the font has a kern-less GPOS we just use advances)."""
    gs, cmap, hmtx = font.getGlyphSet(), font.getBestCmap(), font['hmtx']
    upm = font['head'].unitsPerEm; s = size / upm
    names = [cmap[ord(ch)] for ch in text]
    width = sum(hmtx[n][0] for n in names) * s + track * size * (len(names) - 1)
    cx = {'middle': x - width / 2, 'start': x}[anchor]
    pen = SVGPathPen(gs)
    for n in names:
        gs[n].draw(TransformPen(pen, (s, 0, 0, -s, cx, y)))
        cx += hmtx[n][0] * s + track * size
    return pen.getCommands(), width

display = load(f'{fonts}/bricolage.ttf', {'wght': 800, 'opsz': 96, 'wdth': 100})
mono = load(f'{fonts}/geistmono.ttf', {'wght': 500})
name, nw = run(display, 'Akash Saladi', 118, 600, 168, track=-0.02)
sub, _ = run(mono, 'EDGE AI  ·  QUANTUM ML  ·  FULL-STACK', 22, 600, 222, track=0.06)
site, sw = run(mono, 'saladi.dev', 16, 84, 66, anchor='start')
icon = open(fav).read()
icon_inner = re.search(r"<svg[^>]*>(.*)</svg>", icon, re.S).group(1).replace("id='g'", "id='fav'").replace("url(#g)", "url(#fav)")

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 300" width="1200" height="300" role="img" aria-label="Akash Saladi: Edge AI, Quantum ML, Full-Stack">
<defs>
  <radialGradient id="c" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(230 40) scale(520 300)"><stop offset="0" stop-color="#00d9ff" stop-opacity=".38"/><stop offset="1" stop-color="#00d9ff" stop-opacity="0"/></radialGradient>
  <radialGradient id="v" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(1000 280) scale(560 320)"><stop offset="0" stop-color="#7b61ff" stop-opacity=".45"/><stop offset="1" stop-color="#7b61ff" stop-opacity="0"/></radialGradient>
  <linearGradient id="n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#bfefff"/></linearGradient>
  <clipPath id="r"><rect width="1200" height="300" rx="28"/></clipPath>
</defs>
<style>
  .g{{animation:drift 9s ease-in-out infinite alternate}} .g2{{animation:drift 11s ease-in-out infinite alternate-reverse}}
  @keyframes drift{{to{{transform:translate(60px,14px)}}}}
  .name{{opacity:0;animation:up 1s .15s cubic-bezier(.2,.7,.2,1) forwards}}
  .sub{{opacity:0;animation:up 1s .55s cubic-bezier(.2,.7,.2,1) forwards}}
  .tag{{opacity:0;animation:up .9s .9s cubic-bezier(.2,.7,.2,1) forwards}}
  @keyframes up{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:none}}}}
  @media (prefers-reduced-motion:reduce){{*{{animation:none!important;opacity:1!important}}}}
</style>
<g clip-path="url(#r)">
  <rect width="1200" height="300" fill="#0d1117"/>
  <rect class="g" x="-200" y="-200" width="1000" height="600" fill="url(#c)"/>
  <rect class="g2" x="500" y="0" width="1000" height="600" fill="url(#v)"/>
  <rect width="1200" height="300" rx="28" fill="none" stroke="#ffffff" stroke-opacity=".08" stroke-width="2"/>
</g>
<g class="tag">
  <rect x="40" y="38" width="{56 + sw:.0f}" height="40" rx="20" fill="#ffffff" fill-opacity=".06" stroke="#ffffff" stroke-opacity=".12"/>
  <svg x="48" y="44" width="28" height="28" viewBox="0 0 64 64">{icon_inner}</svg>
  <path fill="#e6edf3" d="{site}"/>
</g>
<path class="name" fill="url(#n)" d="{name}"/>
<path class="sub" fill="#00d9ff" d="{sub}"/>
</svg>'''
open(out, 'w').write(svg); print(len(svg), 'bytes; name width', round(nw))
