"""Check the built example without third-party dependencies."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import sys

root = Path(sys.argv[1]).resolve()
errors = []
class Check(HTMLParser):
    def __init__(self, page):
        super().__init__()
        self.page = page
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'img' and 'alt' not in attrs:
            errors.append(f'{self.page}: image missing alt')
        for key in (['href'] if tag in ('a', 'link') else ['src'] if tag in ('img', 'script') else []):
            value = attrs.get(key, '')
            url = urlsplit(value)
            if not value or url.scheme or url.netloc or value.startswith('#'):
                continue
            target = root / unquote(url.path).lstrip('/') if url.path.startswith('/') else self.page.parent / unquote(url.path)
            if not target.exists():
                errors.append(f'{self.page}: missing {value}')
for page in root.rglob('*.html'):
    Check(page).feed(page.read_text())
for section in ('projects', 'albums', 'works', 'events'):
    assert (root / section / 'index.html').is_file(), section
home = (root / 'index.html').read_text()
events = (root / 'events/index.html').read_text()
album = (root / 'albums/fear-of-music/index.html').read_text()
assert 'Karawane — example reading' in home and 'Karawane — example reading' in events
assert 'Example Space' in events and 'Example Space' in (root / 'events/karawane-reading/index.html').read_text()
assert 'Fear of Music' in home and 'Fear of Music' in album and 'Talking Heads' in album
assert 'In detail' in album and 'Credits' in album
assert 'not an album performed or released by Ball' in album
assert 'The dates, venue, access details, and performer above are fictional' in (root / 'events/karawane-reading/index.html').read_text()
assert 'class="justified-gallery"' in album
assert 'alt="Concentric indigo rings radiating across a lavender field."' in album
assert album.count('<script src="/shortcode-gallery/jquery-3.7.1.min.js"') == 1
assert 'jquery.justifiedGallery.min.js' in album and 'jquery.swipebox.min.js' in album
assert '/shortcode-gallery/' not in home
assert '/shortcode-gallery/' not in events
if errors:
    raise SystemExit('\n'.join(errors))
print('Built output checks passed: sections, local links, images, shared metadata, gallery, tracklist.')
