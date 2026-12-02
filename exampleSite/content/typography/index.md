---
title: "Typography"
subtitle: "A specimen of the theme’s text styles and Markdown elements."
summary: "Headings, paragraphs, links, lists, quotations, code, and tables."
year: "2026"
medium: "Type / text"
artists: [Hugo Ball]
links:
  - label: Browse the demonstration gallery
    url: /gallery/
---
The page title above demonstrates the **level-one heading**. The introduction beneath it is the lead style; the sidebar demonstrates monospace metadata labels and regular detail text. Navigation, the home page’s large headline, card labels, and footer can be seen throughout this example site.

## Heading level two

A paragraph of body text sets the pace. Listening can be an everyday practice: a chair moving across the floor, a distant conversation, the pause before the next note. This longer passage shows line length, spacing, punctuation, and the rhythm of text across several lines.

### Heading level three

Use headings to describe the structure of a work, rather than choosing a level for its appearance alone.

#### Heading level four

Smaller subsections can introduce recording notes or a particular movement.

##### Heading level five

A fifth-level heading marks a subsection within the preceding section.

###### Heading level six

The sixth and final heading level completes the hierarchy.

## Inline text

This sentence includes **strong emphasis**, *emphasis*, ***strong emphasis with italics***, and ~~deleted text~~. Inline code such as `event.start` identifies a field or literal value.

Visit the [gallery demonstration](/gallery/), follow a [link to another heading](#tables), or inspect a plain automatic link: <https://example.org/>. A reference-style [link to the album][album] uses the same link treatment.

Accented names and punctuation remain readable: María, São Paulo, œuvre, “listening,” an em dash — and an en dash in 2025–2026. A footnote adds a small reference marker.[^listening]

A deliberate line break ends here.  
The next line belongs to the same paragraph.

## Quotations

> A room is never entirely silent. Even waiting has a texture.
>
> This is an original demonstration quotation spanning two paragraphs.
>
> > A nested quotation adds another voice.

## Lists

### Unordered list

- Field recordings
- Found objects
  - Wood and paper
  - Metal and glass
- Voices and breath

### Ordered list

1. Find a place to listen.
2. Notice the sounds closest to you.
   1. Follow one sound until it disappears.
   2. Return your attention to the whole room.
3. Write a brief note.

### Task list

These labeled checkboxes are a static record, rather than an interactive form. The theme’s task shortcode associates each checkbox with its description.

- {{< task checked=true >}}Make a recording{{< /task >}}
- {{< task checked=true >}}Write listening notes{{< /task >}}
- {{< task >}}Return to the same place{{< /task >}}

### Definition list

Room tone
: The ambient sound of a space when no deliberate action is taking place.

Score
: A set of instructions, marks, or invitations for a performance.

## Code

A fenced block preserves indentation and uses Hugo’s syntax highlighting:

```toml
[params]
description = "Sound, art, and performance."

[[module.imports]]
path = "github.com/anarchivist/ball"
```

An unlabelled block uses the plain code style:

```
listen
  pause
    listen again
```

## Tables

| Movement | Material | Duration |
| :--- | :---: | ---: |
| Threshold | Voice | 08:12 |
| An open window | Field recording | 12:04 |
| Almost still | Electronics | 06:33 |

## Horizontal rule

A thematic break separates two passages:

---

This paragraph follows the rule.

## Images

![Overlapping indigo circles on a lavender field.](../works/karawane/images/detail.png "Original demonstration artwork")

A standalone Markdown image uses the prose image style. For a group of images, see the [interactive gallery](/gallery/).

## Footnotes

Footnotes appear at the end of the content with a return link to the reference.

[^listening]: An original listening prompt written for this example site. This note demonstrates the default footnote presentation.

[album]: /albums/fear-of-music/
