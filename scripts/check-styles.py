"""Build fixtures for palettes, custom stylesheet ordering, Sass, and path validation."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import shutil
import subprocess
import tempfile

THEME = Path(__file__).resolve().parents[1]
class Styles(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.links = []
        self.feed(text)
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'link' and attrs.get('rel') == 'stylesheet':
            assert attrs.get('integrity', '').startswith('sha256-')
            self.links.append(attrs['href'])

with tempfile.TemporaryDirectory(prefix='ball-styles-') as tmp:
    site = Path(tmp) / 'site'
    shutil.copytree(THEME / 'exampleSite', site, ignore=shutil.ignore_patterns('public', 'resources', '.hugo_build.lock'))
    mod = site / 'go.mod'
    mod.write_text(mod.read_text().replace('=> ../', f'=> {THEME}'))
    config = site / 'hugo.toml'
    original = config.read_text().replace('https://example.org/', 'https://example.org/portfolio/')
    config.write_text(original)
    def build():
        return subprocess.run(['hugo', '--source', str(site), '--panicOnWarning'], capture_output=True, text=True)
    def success():
        result = build()
        assert result.returncode == 0, result.stdout + result.stderr
    def styles(route='index.html'):
        links = Styles((site / 'public' / route).read_text()).links
        files = [site / 'public' / urlsplit(link).path.removeprefix('/portfolio/') for link in links]
        assert all(path.is_file() for path in files)
        return links, [path.read_text() for path in files]
    success()
    links, css = styles()
    assert len(links) == 1
    assert '--ball-text:#333366' in css[0]
    assert '--ball-background:#e5cee8' in css[0]
    assert '--ball-surface:#f2e7f4' in css[0]
    default_link = links[0]
    config.write_text(original + '\n[params.colors]\ntext = "#102030"\n')
    success()
    links, css = styles()
    assert links[0] != default_link and '--ball-text:#102030' in css[0]
    assert '--ball-background:#e5cee8' in css[0]
    assert '--ball-surface:#f2e7f4' in css[0]
    for name, contents in [
        ('css/custom.css', 'body { border-top: 3px solid var(--ball-text); }'),
        ('scss/custom.scss', '@use "hugo:vars" as palette; .footer { color: palette.$text; }'),
        ('scss/extra.sass', '.brand\n  letter-spacing: .1em\n'),
    ]:
        path = site / 'assets' / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(contents)
    # Add the list to the existing params table without defining that table twice.
    custom_config = original.replace('[params]\n', '[params]\ncustomStylesheets = ["css/custom.css", "scss/custom.scss", "scss/extra.sass"]\n')
    palette = '\n[params.colors]\ntext = "#102030"\nbackground = "#FAF8F0"\nsurface = "#ffffff"\n'
    config.write_text(custom_config + palette)
    bio = site / 'content/bio/index.md'
    bio.write_text(bio.read_text() + '\n{{< bandcamp id="1234567890" >}}\n')
    success()
    links, css = styles()
    assert len(links) == 4 and len(set(links)) == 4
    assert 'border-top:3px solid var(--ball-text)' in css[1]
    assert '.footer{color:#102030}' in css[2]
    assert '.brand{letter-spacing:.1em}' in css[3]
    assert '--ball-background:#faf8f0' in css[0] and '--ball-surface:#ffffff' in css[0]
    assert styles('text-home/index.html')[0] == links
    assert 'bgcol=faf8f0/linkcol=102030/' in (site / 'public/bio/index.html').read_text()
    for setting, expected in [
        (original + '\n[params.colors]\ntext = "red; display:none"\n', 'six-digit hex color'),
        (original + '\n[params.colors]\nunknown = "#123456"\n', 'Unknown params.colors key'),
        (original.replace('[params]\n', '[params]\ncustomStylesheets = ["../secret.css"]\n'), 'Invalid custom stylesheet path'),
        (original.replace('[params]\n', '[params]\ncustomStylesheets = ["https://example.org/custom.css"]\n'), 'Invalid custom stylesheet path'),
        (original.replace('[params]\n', '[params]\ncustomStylesheets = ["css/missing.css"]\n'), 'was not found under assets/'),
    ]:
        config.write_text(setting)
        result = build()
        assert result.returncode != 0 and expected in result.stdout + result.stderr, result.stdout + result.stderr
print('Style checks passed: default and partial palettes, ordered CSS/Sass, fingerprints, subpaths, Bandcamp colors, invalid inputs.')
