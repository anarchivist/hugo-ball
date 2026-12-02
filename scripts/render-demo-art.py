"""Regenerate the example's geometric SVG sources and PNG gallery assets.

Requires ImageMagick (`magick`) only when rebuilding artwork, not to run Hugo.
Filled geometry avoids SVG stroke-rendering issues in some rasterizers.
"""
from pathlib import Path
import json
import math
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'exampleSite/artwork'
GALLERY = ROOT / 'exampleSite/content/gallery/images'
INK = '#333366'
PAPER = '#e5cee8'
WASH = '#f4eaf6'
SOURCE.mkdir(exist_ok=True)

def rect(x, y, width, height, fill, stroke='none', line=0):
    return f'<rect x="{x}" y="{y}" width="{width}" height="{height}" fill="{fill}" stroke="{stroke}" stroke-width="{line}"/>'

def circle(x, y, radius, fill='none', stroke=INK, line=12):
    if fill != 'none':
        return f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{fill}"/>'
    # Filled quadrilaterals keep rings visible in rasterizers that drop SVG strokes.
    shapes = []
    for step in range(180):
        a, b = step * math.tau / 180, (step + 1) * math.tau / 180
        points = [(x + r * math.cos(t), y + r * math.sin(t))
                  for r, t in [(radius-line/2, a), (radius+line/2, a),
                               (radius+line/2, b), (radius-line/2, b)]]
        coords = ' '.join(f'{px:.3f},{py:.3f}' for px, py in points)
        shapes.append(f'<polygon points="{coords}" fill="{stroke}"/>')
    return ''.join(shapes)

studies = [
    ('01-study', 960, 720, 'Resonance', 'Concentric indigo rings radiating across a lavender field.',
     ''.join(circle(480, 360, r, line=18) for r in (70, 130, 190, 250, 310)) + circle(480, 360, 25, INK)),
    ('02-study', 720, 960, 'Intervals', 'Stepped indigo bars crossed by a pale horizontal band on lavender.',
     ''.join(rect(70 + i * 100, 110 + i * 95, 65, 740 - i * 95, INK) for i in range(6))
     + rect(35, 430, 650, 95, WASH) + rect(35, 460, 650, 18, INK)),
    ('03-study', 840, 840, 'Counterpoint', 'An indigo checkerboard interrupted by a large lavender circle and a smaller indigo disc.',
     ''.join(rect(60 + x * 120, 60 + y * 120, 120, 120, INK) for y in range(6) for x in range(6) if (x+y) % 2 == 0)
     + circle(420, 420, 235, PAPER, PAPER, 18) + circle(420, 420, 130, INK, INK)),
    ('04-circles', 1080, 720, 'Shared space', 'Overlapping indigo circles on a lavender field.',
     ''.join(circle(x, 360, 210, line=20) for x in (300, 420, 540, 660, 780))),
]
for name, width, height, title, description, shapes in studies:
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">'
           f'<title>{title}</title><desc>{description}</desc>'
           + rect(0, 0, width, height, PAPER) + shapes + '</svg>\n')
    source = SOURCE / f'{name}.svg'
    source.write_text(svg)
    target = GALLERY / f'{name}.png'
    subprocess.run(['magick', '-background', PAPER, str(source), '-strip', '-depth', '8', f'PNG24:{target}'], check=True)
    contrast = subprocess.check_output(['magick', str(target), '-format', '%[fx:standard_deviation]', 'info:'], text=True)
    if float(contrast) < 0.1:
        raise RuntimeError(f'{target.name} rendered without enough visible artwork')
    (GALLERY / f'{name}.png.meta').write_text(json.dumps({'Title': f'{title}. Original demonstration artwork.', 'ImageDescription': description}, indent=2) + '\n')

for section, slug, image in [('projects', 'cabaret-voltaire', '02-study'), ('albums', 'fear-of-music', '01-study'), ('works', 'karawane', '04-circles')]:
    target = ROOT / 'exampleSite/content' / section / slug / 'images/detail.png'
    shutil.copyfile(GALLERY / f'{image}.png', target)
    shutil.copyfile(GALLERY / f'{image}.png.meta', target.with_suffix('.png.meta'))

print("Regenerated four distinct gallery studies and three detail images; visible contrast verified.")
