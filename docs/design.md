# Design notes

OnePageLove's Brutalism portfolio references informed the large type, strong divisions, and direct presentation of content:

- [Ayush Halder Portfolio](https://onepagelove.com/ayush-halder-portfolio/)
- [Belen Jones](https://onepagelove.com/belen-jones/)
- [Experience.Lab](https://onepagelove.com/experience-lab/)

Ball is an original implementation. No images, copy, or code were taken from these sites. The demo artwork is original SVG geometry, with PNG exports for the gallery module.

The palette follows `imprecision/assets/css/custom.css`: indigo `hsl(240, 33%, 30%)` on lavender `hsl(293, 36%, 86%)`. There is no acid yellow. System sans-serif and monospace fonts avoid external font requests.

Accessibility targets WCAG 2.1 AA: semantic landmarks, a visible-on-focus skip link, descriptive navigation, keyboard focus outlines, underlined links, explicit image alternatives, iframe titles, flexible grids, and no theme animation. All text uses the dark indigo against lavender or a lighter lavender surface. Responsive layouts collapse to a single column on narrow screens. Event dates use `time` elements and full offset-bearing timestamps. Visual and assistive technology testing should accompany a production deployment; third-party players and the upstream gallery lightbox require separate review.

Gallery pages load the bundled JavaScript and CSS from `mfg92/hugo-shortcode-gallery` (jQuery, Justified Gallery, and Swipebox). Pages without gallery shortcodes do not load those scripts.

Hugo compiles Dart Sass using the current [css.Sass](https://gohugo.io/functions/css/sass/) API. Templates use the modern layout directories rather than `_default` or legacy `partials` directories.
