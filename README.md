# minchucreations.com

Static site for Minchu Creations. Plain HTML and CSS, no build step, hosted on GitHub Pages.

| Path | Page |
|---|---|
| `index.html` | Home |
| `about/index.html` | About: the brand story |
| `kathebox/index.html` | KatheBox, formerly Photo Culler (beta sign-up) |
| `just-for-you-planner/index.html` | Just For You Planner (not on sale yet; email to hear when it is ready) |
| `planner/` | Redirect to `/just-for-you-planner/`; not in the sitemap |
| `kathebox/pricing/index.html` | KatheBox pricing, trial and licence summary |
| `culler/`, `culler/pricing/` | Redirects to `/kathebox/`; not in the sitemap |
| `privacy/index.html`, `terms/index.html` | Privacy and terms |
| `404.html` | Not found (noindex) |
| `robots.txt`, `sitemap.xml` | Crawler rules (AI crawlers allowed) and page list |
| `llms.txt`, `llms-full.txt` | Summary and full text for AI assistants |
| `assets/site.css`, `assets/site.js` | Shared design system and behaviour |
| `_partials.html` | Head, header and footer to copy into new pages |
| `assets/fonts/` | Nunito Sans (OFL), Latin subset of `brand/fonts/NunitoSans.ttf` |
| `assets/logo/` | Minchu logo SVGs copied from `brand/logo/svg/`; KatheBox logo and mark copied from `branding/` in the `photo-culler` repo |
| `assets/planner/` | Just For You Planner screenshots, 1440x900 WebP, each with a `-dark` version |
| `assets/kathebox/` | KatheBox screenshots, WebP, light only |
| `assets/songs/` | Thumbnails for the YouTube story songs on the home page (`#songs`), 960 px WebP made from `output/<slug>.png` in the `Youtube videos` project; video ids are in its `youtube/uploaded.json` |
| `favicon.*`, `icon-*.png`, `apple-touch-icon.png`, `og-1200x630.png`, `site.webmanifest` | Icons and share image from `brand/logo/` |
| `og-planner.png`, `og-kathebox.png` | Share images for the two product pages |

Run locally (root-relative paths need a server):

```bash
python3 -m http.server 8080
```

Sign-up buttons are `mailto:hello@minchucreations.com` links until a Kit form exists.
`hello@` must forward to the brand Gmail before launch.

## Screenshots in a page

Wrap each one in `<div class="shot">` with its width and height. For a picture with a dark version, add both
files with the classes `show-light` and `show-dark`, the same pair the logos use. The crop is set on the wrapper:
`--ar` shape, `--zoom` size, `--zm` size on phones, `--x` and `--y` start point in percent of the picture. A crop must
not reach past the picture: `--zoom` times `--ar` must be at least the picture's own width divided by its height.

## Release process

- `main` is production. Every push to `main` deploys through `.github/workflows/pages.yml`,
  which copies the repo to `_site/` minus `.git*`, `.github`, `README.md`, `_partials.html` and `brand/`.
- Work happens on feature branches named `<type>-<TICKET>-<slug>` (`feature|bugfix|improvement|integrate`),
  merged into `main` by pull request.
- A release is a tag `vX.Y.Z` on `main` with a GitHub Release describing what changed.

## SEO/AI checklist

For every new or changed page:

- [ ] One `<h1>`; unique `<title>` of at most 60 characters; meta description of at most 155.
- [ ] `canonical` and `og:url` set to the page's own URL; `og:title`, `og:description`, `og:image` with its width, height and alt, `twitter:card`.
- [ ] JSON-LD block before `</head>` (BreadcrumbList on subpages). No `FAQPage`: Google stopped showing it in 2026. Keep the visible questions.
- [ ] No `offers` in the planner's data until a real price is on its page. No ratings or reviews that are not genuine.
- [ ] Write "Minchu Creations" in full; never the short name alone as a brand name.
- [ ] Page listed in `sitemap.xml` with a `lastmod` that changes only when the page really changed; linked from `llms.txt`; key facts and FAQs copied into `llms-full.txt`.
- [ ] Each section opens with a plain, quotable answer. No invented prices, ratings, reviews or user counts.

Manual owner steps after launch (not automated):

- [ ] Verify the domain in Google Search Console and submit `https://minchucreations.com/sitemap.xml`.
- [ ] Do the same in Bing Webmaster Tools (it covers Bing search; whether other assistants use its index is not confirmed).
- [ ] Ask ChatGPT, Claude, Perplexity and Gemini the questions couples ask, and note whether we are cited.
