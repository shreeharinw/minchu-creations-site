# minchucreations.com

Static site for Minchu Creations. Plain HTML and CSS, no build step, hosted on GitHub Pages.

| Path | Page |
|---|---|
| `index.html` | Home |
| `about/index.html` | About: the brand story |
| `kathebox/index.html` | KatheBox, formerly Photo Culler (beta sign-up) |
| `planner/index.html` | Dayframe planner (waitlist) |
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
| `assets/songs/` | Thumbnails for the YouTube story songs on the home page (`#songs`), 960 px WebP made from `output/<slug>.png` in the `Youtube videos` project; video ids are in its `youtube/uploaded.json` |
| `favicon.*`, `icon-*.png`, `apple-touch-icon.png`, `og-1200x630.png`, `site.webmanifest` | Icons and share image from `brand/logo/` |

Run locally (root-relative paths need a server):

```bash
python3 -m http.server 8080
```

Sign-up buttons are `mailto:hello@minchucreations.com` links until a Kit form exists.
`hello@` must forward to the brand Gmail before launch.

## Release process

- `main` is production. Every push to `main` deploys through `.github/workflows/pages.yml`,
  which copies the repo to `_site/` minus `.git*`, `.github`, `README.md`, `_partials.html` and `brand/`.
- Work happens on feature branches named `<type>-<TICKET>-<slug>` (`feature|bugfix|improvement|integrate`),
  merged into `main` by pull request.
- A release is a tag `vX.Y.Z` on `main` with a GitHub Release describing what changed.

## SEO/AI checklist

For every new or changed page:

- [ ] One `<h1>`; unique `<title>` under 60 characters; meta description under 160.
- [ ] `canonical` and `og:url` set to the page's own URL; `og:title`, `og:description`, `og:image`, `twitter:card`.
- [ ] JSON-LD block before `</head>` (BreadcrumbList on subpages; FAQPage text identical to the visible FAQ).
- [ ] Page listed in `sitemap.xml` with a fresh `lastmod`; linked from `llms.txt`; key facts and FAQs copied into `llms-full.txt`.
- [ ] Each section opens with a plain, quotable answer. No invented prices, ratings, reviews or user counts.

Manual owner steps after launch (not automated):

- [ ] Verify the domain in Google Search Console and submit `https://minchucreations.com/sitemap.xml`.
- [ ] Do the same in Bing Webmaster Tools (Bing's index powers ChatGPT search and Copilot).
- [ ] Ask ChatGPT, Claude, Perplexity and Gemini the questions couples ask, and note whether we are cited.
