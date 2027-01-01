# Design system

## Brand color

The 9xADN brand color is turquoise `#00A39A`. Tokens live in `:root` in `estil.css`.

| Token | Value | Use |
| --- | --- | --- |
| `--brand` | `#00A39A` | The "9x" in the wordmark, the "9x" icon, eyebrow dot, focus rings and progress indicators |
| `--brand-dark` | `#00756E` | Primary buttons with white text, text links and step numbers |
| `--brand-hover` | `#00635C` | Primary button hover |
| `--brand-active` | `#005A54` | Primary button pressed state |
| `--brand-light` | `#E6F6F4` (dark mode: `#0E3330`) | Subtle backgrounds for badges and step numbers |
| `--brand-on-dark` | `#4FD8CF` | Links and focus rings on dark sections |

### Where to use it

- The "9x" in the wordmark. The brand is written as one wordmark, **9xADN**, in bold Inter Tight: the "9x" in turquoise `#00A39A` and "ADN" in near-black `#0B0B0B` (light `#F1F2F3` on the dark footer), in both the header and the footer. There is no separate mark next to the name. The link keeps the accessible name "9xADN".
- The icon (favicon, app icon and Apple touch icon) is a bold "9x" in turquoise `#00A39A` on white, set in Inter Tight Bold and converted to paths. The letters are large in the frame with tightened spacing so the mark stays readable at 16 px. Icon links carry `?v=` so browsers fetch the new icon.
- Primary action buttons, including hover and pressed states.
- Text links, keyboard focus rings, the eyebrow dot and badge, step numbers and progress indicators.
- The website and, when it is aligned, the app.

### Where not to use it

- Do not use brand color for page backgrounds or large sections. Keep pages white and headings and body text near-black `#0B0B0B`.
- Do not use it as a template color or recolor the template cards with it. Each template keeps its own color, and Shared memory is lime green so it remains distinct from the brand.
- Keep secondary buttons, operating-system download choices and template card actions neutral.
- Do not put white normal-size text on `#00A39A`, or use `#00A39A` for normal-size text on white: the contrast is 3.13:1. White on `#00756E`, and `#00756E` on white, is 5.57:1, which meets WCAG AA.
- Use the brand color sparingly so the colored template cards remain the visual focus.

## Organism images

Each homepage template has one color and one organism image.

| Template | Color |
| --- | --- |
| Shared memory | Lime / chartreuse green |
| Integral Defense | Cobalt blue |
| SEO Technical Guardian | Amber |
| Google Ads | Rose |
| GEO Entity & Authority | Violet |
| Start blank | Graphite |

The motif is an abstract living digital organism: translucent frosted membranes, fine branching filaments, and a softly glowing nucleus. Each template has a distinct motif.

Every image uses the same diffused upper-left light and a near-frontal camera. One organism sits centered on a light tint of its color, deepening toward the bottom. The lower area stays free for text.

Do not use stock photos, people, objects, text, logos, mixed palettes, robots, brains, or realistic or unsettling biology.

Reuse the same images and colors on the app’s first-run screen and in the New organism dialog. Use 3:4 master crops.

Shared memory uses lime `#A8DC16` for its label dot and `#608B08` as the card's base tint.

Site files live in `assets/img/organisms/`, as WebP with a JPG fallback.

## Header navigation

From left to right: the 9xADN wordmark; Organisms (`/#use-cases` templates) · How it works · Signals · Feedback; then the EN · CA · ES switcher and the primary "Download 9xADN" button.

- Header navigation links are near-black (ink). The only brand color in the header is the "9x" of the wordmark and the Download button (`#00756E` background, white text). A hover underline is fine.
- Security & FAQ is linked from the footer of every page, not from the header.
