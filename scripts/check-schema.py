"""Integration checks for JSON-LD defaults, overrides, omission, and escaping."""
from html.parser import HTMLParser
from pathlib import Path
import json
import subprocess
import tempfile

THEME = Path(__file__).resolve().parents[1]

class JsonLD(HTMLParser):
    def __init__(self):
        super().__init__()
        self.collecting = False
        self.parts = []
        self.entities = []
    def handle_starttag(self, tag, attrs):
        if tag == 'script' and dict(attrs).get('type') == 'application/ld+json':
            self.collecting = True
            self.parts = []
    def handle_data(self, data):
        if self.collecting:
            self.parts.append(data)
    def handle_endtag(self, tag):
        if tag == 'script' and self.collecting:
            self.entities.append(json.loads(''.join(self.parts)))
            self.collecting = False

def entities(path):
    parser = JsonLD()
    parser.feed(path.read_text())
    return parser.entities

with tempfile.TemporaryDirectory(prefix='ball-schema-') as tmp:
    site = Path(tmp)
    (site / 'hugo.toml').write_text('baseURL = "https://example.org/portfolio/"\nlocale = "en-US"\n[[module.imports]]\npath = "github.com/anarchivist/ball"\n')
    (site / 'go.mod').write_text(f'module example.org/schema-test\n\ngo 1.22.0\nrequire github.com/anarchivist/ball v0.0.0\nreplace github.com/anarchivist/ball => {THEME}\n')
    title = 'Sound "&" </script><script>alert(1)</script>'
    def page(section, slug, extra=''):
        path = site / 'content' / section / slug / 'index.md'
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f'---\ntitle: {json.dumps(title)}\ndate: 2020-01-01\nsummary: "A shared description"\n{extra}---\nExample.\n')
    for section in ('albums', 'projects', 'works'):
        page(section, 'minimal')
    page('albums', 'full', 'release:\n  artist: Example Band\n  catalog: CAT001\nschema:\n  artist_type: MusicGroup\ntracklist: [First, Second]\nyear: "2025"\n')
    album_path = site / 'content/albums/full/index.md'
    album_path.write_text(album_path.read_text().replace('release:', 'cover:\n  src: cover.svg\n  alt: Geometric study\nrelease:'))
    (album_path.parent / 'cover.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" width="10" height="10"/>')
    page('events', 'full', 'event:\n  start: "2025-01-01T19:00:00-08:00"\n  end: "2025-01-01T21:00:00-08:00"\n  venue: Example Space\n  location: Seattle, WA\n  status: Cancelled\nartists: [Example Artist]\n')
    page('works', 'visual', 'schema:\n  type: VisualArtwork\nmedium: Paper\nartists: [Example Artist]\n')
    page('works', 'score', 'schema:\n  type: MusicComposition\n')
    page('events', 'concert', 'schema:\n  type: MusicEvent\nevent:\n  start: "2025-01-01T19:00:00-08:00"\n')
    page('notes', 'unrelated')
    def build():
        return subprocess.run(['hugo', '--source', str(site), '--panicOnWarning'], capture_output=True, text=True)
    result = build()
    assert result.returncode == 0, result.stdout + result.stderr
    def entity(section, slug):
        path = site / 'public' / section / slug / 'index.html'
        data, = entities(path)
        assert data['name'] == title
        assert data['description'] == 'A shared description'
        assert data['url'] == f'https://example.org/portfolio/{section}/{slug}/'
        assert data['@id'] == data['url'] + '#entity'
        assert '</script><script>alert' not in path.read_text()
        return data
    for section, expected in [('albums', 'MusicAlbum'), ('projects', 'CreativeWork'), ('works', 'CreativeWork')]:
        data = entity(section, 'minimal')
        assert data['@type'] == expected
        assert not {'image', 'creator', 'byArtist', 'dateCreated', 'numTracks'} & data.keys()
    data = entity('albums', 'full')
    assert data['byArtist'] == [{'@type': 'MusicGroup', 'name': 'Example Band'}]
    assert data['image'] == 'https://example.org/portfolio/albums/full/cover.svg'
    assert data['identifier'] == 'CAT001' and data['numTracks'] == 2
    assert data['dateCreated'] == '2025'
    assert data['track']['itemListElement'][1]['item'] == {'@type': 'MusicRecording', 'name': 'Second'}
    data = entity('events', 'full')
    assert data['@type'] == 'Event'
    assert data['startDate'] == '2025-01-01T19:00:00-08:00'
    assert data['endDate'] == '2025-01-01T21:00:00-08:00'
    assert data['location'] == {'@type': 'Place', 'name': 'Example Space', 'address': 'Seattle, WA'}
    assert data['eventStatus'] == 'https://schema.org/EventCancelled'
    assert data['performer'][0]['name'] == 'Example Artist'
    assert entity('works', 'visual')['artMedium'] == 'Paper'
    assert entity('works', 'score')['@type'] == 'MusicComposition'
    assert entity('events', 'concert')['@type'] == 'MusicEvent'
    assert not entities(site / 'public/notes/unrelated/index.html')
    assert not entities(site / 'public/albums/index.html')
    page('works', 'invalid', 'schema:\n  type: MusicAlbum\n')
    result = build()
    assert result.returncode != 0 and 'Unsupported schema.type' in result.stderr + result.stdout
print('Schema checks passed: defaults, optional metadata, overrides, omitted fields, URL paths, JSON escaping, invalid types.')
