# Ball

A standalone Hugo module for musician and artist portfolios. Deep indigo and pale lavender, large typography, exposed borders, and a compact index of projects, albums, works, and events. No Hugo Blox, Tailwind, or external fonts. Optional galleries use the JavaScript supplied by the `mfg92/hugo-shortcode-gallery` Hugo module.

Requires Hugo ≥ 0.160.0, Go for Hugo Modules, and **Dart Sass** on `PATH`. Sass is compiled with Hugo's `css.Sass` pipeline. Install the Dart Sass executable (not the old Ruby Sass gem).

## Preview

From this directory:

```sh
hugo server --source exampleSite
```

The demo opens with the artist portrait and brief biography at `/`. It includes `/about/`, `/bio/`, and `/text-home/` (the previous text-led home, linked from the artist home). Navigation also links to `/gallery/` (a four-image gallery with captions and a lightbox) and `/typography/` (headings, inline text, lists, quotations, code, tables, images, and footnotes).

The demo's `go.mod` resolves the theme locally. The demo uses Hugo Ball’s name and a public-domain historical portrait alongside Wikipedia-based historical examples, clearly labeled fictional event programs, and original geometric artwork. See [asset credits](docs/asset-credits.md) for the portrait and text sources. No content or assets were migrated from `imprecision`.

## Use in another site

Initialize a Hugo module in your site, then add this to `hugo.toml` once this repository is available at the module path:

```toml
baseURL = "https://example.org/"
locale = "en-US"
title = "Artist name"
timeZone = "America/Los_Angeles"

[[module.imports]]
path = "github.com/anarchivist/ball"

[params]
description = "Sound, art, and performance."
footer = "Independent sound / art / action"
```

For local development, use a `replace github.com/anarchivist/ball => /absolute/path/to/ball` directive in the consuming site's `go.mod`, as the demo does. The module path is a declaration; this work has not published the module.

Create `_index.md` pages under `content/projects`, `content/albums`, `content/works`, and `content/events` to enable navigation and home sections. Add optional navigation entries through `menus.main` in TOML. The home page's YAML `title`, `eyebrow`, and `location` control the hero; its Markdown body supplies the introduction. Cards use Hugo's weight ordering; events use their structured start and end timestamps.

See [the content model](docs/content-model.md) for YAML examples and [design notes](docs/design.md) for references and accessibility decisions.

Detail pages emit Schema.org JSON-LD from the same YAML metadata: albums use `MusicAlbum`, projects and works use `CreativeWork`, and events use `Event`. See the content model for supported subtype overrides.

## Artist home variant

To use the portrait-and-bio layout at the site root, set `layout: artist-home` in `content/_index.md` and place the portrait alongside it. See [the content model](docs/content-model.md#artist-home-variant) for a complete YAML example. The example selects this layout by default. For a text-led home, use `layout: text-home`; both layouts display the same portfolio sections. Omitting `layout` also uses the text-led layout.

About and Bio use `layout: info`, a prose layout without a portfolio metadata sidebar. The example copy and historical portrait of Hugo Ball are placeholders for the artist’s own material.

## Simpler home pages

Both home variants support the same site setting in `hugo.toml`:

```toml
[params.home]
sections = "none"
```

Choose `"items"` (the default) for sections with item previews, `"links"` for section headings and links without items, or `"none"` for just the home introduction. Individual pages can override this with YAML `home.sections`. Navigation and section index pages stay available.

## Colors and custom styles

Set the palette in `hugo.toml` (shown with the existing defaults):

```toml
[params.colors]
text = "#333366"
background = "#e5cee8"
surface = "#f2e7f4"
```

`text` also controls borders and focus outlines; `surface` colors panels such as the portrait and player containers. Each value is a six-digit hex color. Omit any key to keep its default. Bandcamp players use the configured text and background colors.

To load a user stylesheet after the theme CSS, create `assets/css/custom.css` and configure:

```toml
[params]
customStylesheets = ["css/custom.css"]
```

Paths are relative to `assets/`, and files load in list order. CSS, SCSS, and Sass are supported; Sass is compiled with Hugo’s Dart Sass pipeline. Files are minified and fingerprinted. Missing files, unsupported paths, and invalid palette values fail the build.

CSS can use or override `--ball-text`, `--ball-background`, and `--ball-surface`. See [styling documentation](docs/styling.md) for examples and scope.

## Authoring

```sh
hugo new content albums/my-record/index.md
hugo new content events/my-performance/index.md
```

Archetypes start as drafts. Remove `draft: true` when ready. Use page bundles for cover and gallery images. Add galleries with `{{< gallery match="images/*.jpg" >}}` in the Markdown body and image descriptions in `.meta` sidecars. Keep metadata shared by home, section, and detail views in frontmatter.

Use the palette settings and custom stylesheets for color and typography changes. A full `assets/scss/ball.scss` override is also supported for larger redesigns. Template overrides follow Hugo's current `layouts/`, `_partials/`, and `_shortcodes/` conventions. Raw HTML in Markdown is unnecessary and remains disabled.

## Rebuild demonstration artwork

The gallery’s editable SVG sources live in `exampleSite/artwork/`. With ImageMagick installed, run `python3 scripts/render-demo-art.py` to regenerate the PNGs and matching detail images. Hugo does not require ImageMagick to build the checked-in examples.

## Verification

```sh
hugo --source exampleSite --destination /tmp/ball-public --panicOnWarning
python3 scripts/check-output.py /tmp/ball-public
python3 scripts/check-schema.py
python3 scripts/check-home-variants.py
python3 scripts/check-styles.py
```

The output check verifies local links and image files, required sections, and shared event/album metadata. It does not replace browser or assistive technology testing.
