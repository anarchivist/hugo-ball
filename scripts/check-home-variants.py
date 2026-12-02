"""Build both home variants and check visibility settings and portrait validation."""
from pathlib import Path
import shutil
import subprocess
import tempfile

THEME = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory(prefix='ball-homes-') as tmp:
    site = Path(tmp) / 'site'
    shutil.copytree(THEME / 'exampleSite', site, ignore=shutil.ignore_patterns('public', 'resources', '.hugo_build.lock'))
    mod = site / 'go.mod'
    mod.write_text(mod.read_text().replace('=> ../', f'=> {THEME}'))
    def build():
        return subprocess.run(['hugo', '--source', str(site), '--panicOnWarning'], capture_output=True, text=True)
    result = build()
    assert result.returncode == 0, result.stdout + result.stderr
    output = site / 'public'
    html = (output / 'index.html').read_text()
    assert 'class="artist-hero"' in html and 'class="hero"' not in html
    assert 'src="/portrait.jpg"' in html and 'loading="eager"' in html
    assert 'href="/bio/"' in html and 'href="/about/"' in html
    assert 'href="/text-home/"' in html
    assert '/artist-home/' not in html
    assert not (output / 'artist-home/index.html').exists()
    for page in ('about', 'bio'):
        html = (output / page / 'index.html').read_text()
        assert 'info-content' in html and 'class="metadata"' not in html
    preview = (output / 'text-home/index.html').read_text()
    assert 'class="hero"' in preview and 'class="artist-hero"' not in preview
    assert 'portrait.jpg' not in preview
    config = site / 'hugo.toml'
    original_config = config.read_text()
    home = site / 'content/_index.md'
    original_home = home.read_text()
    text_home = site / 'content/text-home/index.md'
    original_preview = text_home.read_text()
    def check_mode(html, mode):
        for section in ('projects', 'albums', 'works', 'events'):
            assert (f'id="section-{section}"' in html) == (mode != 'none')
        assert ('class="card"' in html) == (mode == 'items')
        assert ('class="event-group"' in html) == (mode == 'items')
        assert 'Main navigation' in html
    for mode in ('items', 'links', 'none'):
        config.write_text(original_config.replace('sections = "items"', f'sections = "{mode}"'))
        result = build()
        assert result.returncode == 0, result.stdout + result.stderr
        check_mode((output / 'index.html').read_text(), mode)
        check_mode((output / 'text-home/index.html').read_text(), mode)
        assert 'class="card"' in (output / 'albums/index.html').read_text()
    for path, mode in [(home, 'links'), (text_home, 'items')]:
        path.write_text(path.read_text().replace('---\n', f'---\nhome:\n  sections: {mode}\n', 1))
    result = build()
    assert result.returncode == 0, result.stdout + result.stderr
    check_mode((output / 'index.html').read_text(), 'links')
    check_mode((output / 'text-home/index.html').read_text(), 'items')
    home.write_text(original_home)
    text_home.write_text(original_preview)
    config.write_text(original_config.replace('sections = "items"', 'sections = "invalid"'))
    result = build()
    assert result.returncode != 0 and 'home.sections must be' in result.stdout + result.stderr
    config.write_text(original_config.replace('sections = "items"', ''))
    result = build()
    assert result.returncode == 0, result.stdout + result.stderr
    check_mode((output / 'index.html').read_text(), 'items')
    check_mode((output / 'text-home/index.html').read_text(), 'items')
    config.write_text(original_config)
    # The text-led variant also works as the actual root home, with or without an explicit layout.
    for content in (original_preview, original_preview.replace('layout: text-home\n', '')):
        home.write_text(content)
        result = build()
        assert result.returncode == 0, result.stdout + result.stderr
        assert 'class="hero"' in (output / 'index.html').read_text()
    home.write_text(original_home.replace('  src: portrait.jpg\n', ''))
    result = build()
    assert result.returncode != 0 and 'Invalid bundle image path' in result.stdout + result.stderr
print('Home checks passed: artist default, linked text-led preview, navigation, section modes and overrides, portrait validation.')
