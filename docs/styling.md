# Colors and user stylesheets

## Palette

Configure a site-wide palette in `hugo.toml`:

```toml
[params.colors]
text = "#333366"
background = "#e5cee8"
surface = "#f2e7f4"
```

These defaults preserve the indigo and lavender appearance. Each value must be a quoted six-digit hexadecimal color. Values are normalized to lowercase, and missing keys retain their defaults. Unknown keys and invalid colors fail the build.

| Setting | CSS property | Used for |
| --- | --- | --- |
| `text` | `--ball-text` | Text, links, borders, focus outlines, reversed panels |
| `background` | `--ball-background` | Page background, reversed text, selection text |
| `surface` | `--ball-surface` | Light panels, portrait surround, player containers, skip link |

The values are passed into Hugo’s Sass pipeline and exposed as CSS custom properties on `:root`. They apply to both home variants, all content and index pages, and error pages. Bandcamp embed URLs use the configured `text` and `background` values without their leading `#`.

Gallery artwork and the historical portrait retain their own colors. Upstream gallery assets and syntax highlighting have their own color rules. Subvert controls its embedded player’s appearance. These settings do not recolor those assets or interfaces.

Choose text/background and text/surface combinations with at least 4.5:1 contrast for normal text, and verify visible focus and component contrast when changing the palette. User-selected colors and custom CSS are not automatically certified as accessible.

## Custom stylesheet injection

Create stylesheet files beneath the consuming site’s `assets/` directory, then configure their paths in order:

```toml
[params]
customStylesheets = ["css/custom.css", "scss/overrides.scss"]
```

If `[params]` already exists, add the key to that table rather than declaring the table again. No custom stylesheet is loaded by default. No JavaScript is required.

The theme emits these links immediately after its own stylesheet in the document head. Stylesheets retain list order so later rules can override earlier rules with equivalent specificity. Gallery assets inserted by the upstream shortcode appear later in the page; use appropriate selectors if overriding them.

Plain CSS is supported directly. Files ending in `.scss` or `.sass` are compiled with `css.Sass` using Dart Sass. All files are minified and fingerprinted and receive integrity attributes. Asset URLs respect Hugo’s base URL, including sites deployed under a subpath.

Paths must be relative to `assets/`, use letters, numbers, underscores, hyphens, dots, or slashes, and end in `.css`, `.scss`, or `.sass`. Do not include `assets/` itself, a leading slash, `..`, wildcards, query strings, or an external URL. Missing files and invalid paths fail the build. Put existing static stylesheets under `assets/` to use this option.

Example `assets/css/custom.css`:

```css
body {
  font-family: Georgia, serif;
}

.footer {
  border-top-width: 4px;
}

.artist-portrait {
  background: var(--ball-surface);
}
```

For CSS-only palette overrides:

```css
:root {
  --ball-text: #142b24;
  --ball-background: #edf2e8;
  --ball-surface: #ffffff;
}
```

The TOML palette is preferable when the Bandcamp player should match: CSS properties cannot alter colors inside a third-party iframe.

A custom Sass file may use the same CSS properties or access the configured Sass values:

```scss
@use "hugo:vars" as palette;

.footer {
  border-color: palette.$text;
  background: var(--ball-surface);
}
```

An entire replacement `assets/scss/ball.scss` remains possible. If it references the injected palette, use `@use "hugo:vars"`; it receives `text`, `background`, and `surface`. Prefer a custom stylesheet for small changes so future theme improvements remain available.
