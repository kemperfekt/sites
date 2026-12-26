# sites

Landing pages of the Attention Matters brand family, built with [Hugo](https://gohugo.io/) and served from one small container image on [fruehlux](https://github.com/attentionmatters-dev/fruehlux) (ADR-0020 there).

| Address | Source | State |
| --- | --- | --- |
| attentionmatters.dev | `sites/attentionmatters.dev/` | Live; homepage and journal, also hosts the legal texts for all domains |
| attentionmatters.dev/fruehlux/ | `sites/attentionmatters.dev/content/de/fruehlux.md` | Project page |
| attentionmatters.dev/klarflux/ | `sites/attentionmatters.dev/content/de/klarflux.md` | Project page |
| attentionmatters.dev/halokline/ | `sites/attentionmatters.dev/content/de/halokline.md` | Project page |
| attentionmatters.dev/wuffchat/ | `sites/attentionmatters.dev/content/de/wuffchat.md` | Project page with a link to the chat on app.wuffchat.de |

The site is German and English (ADR-0026 in fruehlux), under `/de/` and `/en/`; the table leaves the prefix out. The project pages live under their own path on attentionmatters.dev (ADR-0024 in fruehlux). The project domains fruehlux.de, klarflux.de, halokline.de and wuffchat.de redirect there permanently; fruehlux answers those redirects, this image does not serve them.

## Languages

German is the source: pages and journal posts are written in `content/de/`. The English pages in `content/en/` are written by `tools/translate.py` with the OpenAI API: the workflow *Translate* runs once a pull request is ready (not a draft) and commits the English pages of changed German pages to the pull request; drafts are not translated. A ready pull request whose English pages are missing or outdated fails *Checks*. Each English page records a fingerprint of its German source (`sourceHash`) and, if made by the tool, `machineTranslated: true`, which the footer shows as a note. The English page keeps its own `slug` and `seoTitle`. A hand correction of an English page stays until the German source changes. The legal texts carry `translate: false`; their English versions are kept by hand from the brand repository. Template strings are in `themes/attention-matters/i18n/`.

nginx sends a path without a language prefix (`/`, `/fruehlux/`, old links) to `/de/…` if German is the browser's first language, otherwise to `/en/…` (302, no script, no cookie). A request that names no language, as search engines do, goes permanently to `/de/…` (301, ADR-0039 in fruehlux). The header links to the same page in the other language.

The workflow needs two repository secrets: `OPENAI_API_KEY` and `SITES_PUSH_TOKEN` (fine-grained token, contents and pull requests: write on this repository only).

A project page is a content file with `layout: "project-page"` and the front matter `mark`, `project`, `outcome`, `repo`, `story` and, optionally, `cta`, `architecture` and `performance`. It has four tabs on one page, switched by CSS `:target` without a script: *Überblick* (repository, stack, story), *Leistung* (`#performance`), *Architektur* (`#architecture`) and *Journal* (all posts of the project). Without an anchor the overview shows.

- **Leistung** shows the project's status and figures from `data/outcome.json` (see *Outcome figures*; the figures of a project are laid out in `partials/figures/<mark>.html`), its hypotheses (`performance.hypotheses`, until then a placeholder) and its quality goals with their standard (`performance.quality`: `label`, `norm`, `text`), plus an optional `performance.source` line and `performance.note` for a project without figures.
- **Architektur** shows six fixed facts (`architecture.facts`: `type`, `runtime`, `tech`, `model`, `gdpr`, `cost`), a diagram (`partials/diagrams/<mark>.html`, labels in `i18n/`) and at most three decisions and three security points (`architecture.decisions`, `architecture.security`: `label`, optional `adr` and `url`). Only what the project's public repository already states goes here; no hosts, ports or configuration. A project without them shows `architecture.note`.

The project tiles on the home page and on the projects page show the status from `data/outcome.json` (`preparing = true` in `params.projects` shows "In Vorbereitung"); the whole tile links to the project page.

## Writing

Page texts and journal posts follow the owner's tone-of-voice guide, which is kept privately: one moment per post with a takeaway for the reader, at most 500 words, titles without technical terms, and a separate check step after writing. Posts that touch a red flag (security details, private infrastructure, internal figures and others listed in [`CLAUDE.md`](CLAUDE.md)) wait for the owner: the CI step *Red flags* matches changed German content against terms from the secret `SITES_RED_FLAGS` (locally the git-ignored file `.redflags`) and fails until the owner sets the label `red-flag-ok`.

The glossary (`content/de/glossar/`, footer link, English `/en/glossary/`) explains one term per page by the same guide, as schema.org `DefinedTerm` in microdata. Its front matter lists the spellings under `match`; `tools/link_glossary.py` links the first use of each term in every German post and entry with the shortcode `{{< g "key" >}}…{{< /g >}}`, which shows the definition on hover and leads to the entry. *Checks* fails when a term is used without its link. Linking does not change the text, so a current English page gets the link too (spellings under `matchEn`) and is not translated again. Each entry lists the posts that link to it.

### How a text is made

Journal posts and glossary entries are generated once and then frozen, like a container image: the result is stored in Git, and the website build uses no language model.

1. **Recipe:** the owner's editorial session, with a recipe kept outside this repository, does the steps: collect facts from the public repositories fruehlux, klarflux, dogbot and halokline (this repository may support a story, never start one), choose the moment, write by the guide, review with a fresh context, link the glossary. The owner starts it in a Claude session, for example with "Schreib den nächsten Beitrag".
2. **Inventory:** [`editorial/inventory.toml`](editorial/inventory.toml) records for every text its sources, the reader's question, the review and a fingerprint of the reviewed text. It lies outside `content/`, so that a change there does not trigger a new translation.
3. **Check:** `tools/check_editorial.py` (part of `tools/check.sh`) fails when a text has no entry, an address, date or project changed, a source is not public, a text has more than 500 words, or a reviewed text was changed without a new review. Texts from recipe 2 on also need a search title (`seoTitle`), a description of 70 to 160 characters and a link that leads on. `--open` lists the texts still to do.

A failed run leaves the published text in place, and every change is a pull request that can be reverted. A text is only written again for a reason: a wrong fact, a changed rule or the owner's request.

## Navigation and look

The pages follow the light or dark mode of the device. On phones they behave like an app: a bottom tab bar with the four areas Start, Projects, Journal and About (`/de/`, `/de/projekte/`, `/de/journal/`, `/de/ueber-mich/`; English `/en/`, `/en/projects/`, `/en/journal/`, `/en/about/`), a back link and a large title on sub pages, swipeable project cards. Wider screens show the same areas in the header. The contact button is on every page. Each project keeps its colour on cards, journal rows and filters. All of it is plain CSS; no script.

The home page follows the questions of its main visitor, someone with a role to fill: claim, leading question and lead (`question`, `lead`: am I right here?), profile card with contact (`card`: who is this?), the questions (are these my questions?), applications (what came out of it?) and journal (how does he work?). The questions and their answers live on one page, `content/<lang>/fragen.md` (`/de/fragen/`, `/en/questions/`), one `##` heading with a fixed anchor per question; the home page shows each question as a row that opens a teaser (the first sentences of the answer, taken from this page at build time, so an answer starts with its main point) and a link to the full answer. A `###` question deepens the one above it and appears on this page only. Links there use `relref`, so the build fails if a target is missing or not published yet.

After every journal post, on the applications page and on the questions page, one invitation to get in touch follows the text (`partials/contact-invite.html`, wording in `i18n/`, address from the home page's `contact`). *Email* opens a draft in the visitor's mail program that names the page by title and canonical address; the visitor can change everything and sends it themselves. The site neither sends nor stores a message. `tools/check_sites.py` checks that the invitation stands there once and that the draft names the right page.

The texts of the About page live in the home page's front matter: `about` and `seeking` (profile), `card` (short version for the profile card on the home page), professional experience (`experienceLabel`, `experience`) and "Why a lab?" (`storyLabel`, `why`, `lab`, `story`). The journal filter by project is a page per project, `/<lang>/journal/<project>/`; nginx redirects the old addresses `/<lang>/projects/<project>/` there (301).

## Web analytics

The pages count views and clicks on contact links with Umami, run by ourselves (ADR-0037 and ADR-0038 in fruehlux). `themes/attention-matters/static/js/count.js` is the only script: it sends the page address, the domain a visit comes from, `utm_` parameters and the events `contact-email`, `contact-phone`, `contact-linkedin` and `contact-github` to `/api/send` on the same domain. No cookies, nothing stored in the browser, nothing sent with Do Not Track or Global Privacy Control. The privacy statement describes exactly this; change both together. A site takes part through `[params.analytics]` in its `hugo.toml` (`website`: ID in Umami, `domain`); without it no script is loaded.

To recognise a source, add for example `?utm_source=linkedin` to a link.

## Search engines and AI assistants

attentionmatters.dev is open to search engines (owner, 2026-12-12). Every page names its canonical URL and its other language (`hreflang`, with the English page as `x-default`); Hugo writes a sitemap per language and an index at `/sitemap.xml`. A page with `robots: "noindex"` and `sitemap: {disable: true}` in its front matter stays out (the legal texts). `static/robots.txt` lets AI assistants search and cite the pages but keeps crawlers that collect training data out. `/llms.txt` ([llmstxt.org](https://llmstxt.org/)) is built from the English home page: projects, journal posts and contact, as plain text.

A page can carry `seoTitle` and `seoDescription`, its title and text for search results; the visible heading stays `title`, the visible text `description`. The journal per application takes both from `i18n/`. `tools/check_sites.py` fails if two pages of one language share a title or a description.

**Addresses stay.** The address of a page comes from its file name, never from its title. When a page is removed or renamed, its old address gets a permanent redirect to an equivalent page (`deploy/nginx.conf`) and a line in `deploy/moved.txt`; without an equivalent page it stays a 404 (`-` in the list). The image workflow builds the state before the change and fails if one of its addresses no longer answers (`tools/check_addresses.py`). `tools/check_sites.py` fails if canonical, `hreflang`, sitemap and robots.txt contradict each other.

## Layout

| Path | Content |
| --- | --- |
| `themes/attention-matters/` | Shared theme: design tokens, fonts (Fira Sans, Fira Code, SIL Open Font License, self-hosted), brand marks, layouts. Source of truth for the design is `docs/brand/` in the brand repository. |
| `sites/<domain>/` | One Hugo project per domain: `hugo.toml` (title, mark, languages, projects, menus) and `content/de/`, `content/en/`. |
| `deploy/nginx.conf` | Serves each site by host name on port 8080; unknown hosts get 404; language redirect by `Accept-Language`, permanently to German for requests without one, such as search engines (ADR-0039 in fruehlux); strict Content-Security-Policy (scripts and connections only from the own domain). |
| `Dockerfile` | Builds every site with the pinned Hugo release, then copies them into an unprivileged nginx image. |
| `editorial/` | Inventory of the journal and glossary texts: their sources and reviews. |
| `docs/factory.md` | Building blocks shared with the other projects and their status |
| `tools/` | Checks shared with the other projects (commit hygiene, pull request title, action pins, attribution removal) the site checks and the translation tool `translate.py`. |

## Add a project page

1. Copy `sites/attentionmatters.dev/content/de/fruehlux.md` to `<project>.md` and change its front matter and texts; the English page follows from the workflow *Translate*. `mark` picks the logo and accent colour; add the mark to `themes/attention-matters/assets/marks/` and its favicon to `static/favicons/`.
2. Add a tile to `params.projects` in `sites/attentionmatters.dev/hugo.toml` with `page = "/<project>"`; its text is the page's `outcome`.
3. If the project has its own domain, add a redirect to the page in fruehlux (`apps/redirects/`).

A site on its own domain (a folder under `sites/`, a line in the map in `deploy/nginx.conf`, an `Ingress` in fruehlux) is for a product that is more than a project page.

## Outcome figures

The workflow *Outcome figures* runs daily and writes `sites/attentionmatters.dev/data/outcome.json` with the public figures from Prometheus on the owner's NAS (ADR-0034 in attentionmatters-dev/fruehlux): availability of the public addresses over 30 days, fruehlux's time from change to live with its DORA level, WuffChat's answer quality from its weekly evaluation with three checks (stays in role, no risky advice, AI notice on the chat page), Klarflux's days from finding to application, precision and recall (an estimate) from its daily run, in whole numbers and never with the number of postings or applications behind them, plus a status per project at export time (fruehlux: every public address answers; WuffChat: the chat answers; Klarflux: the last run is at most 26 hours old). It joins the tailnet under `tag:metrics` through a Tailscale trust credential for this repository's `main` branch (repository variables `TAILSCALE_METRICS_CLIENT_ID` and `NAS_TAILNET_ADDRESS`), opens a pull request with `SITES_PUSH_TOKEN` and enables auto-merge (repository setting *Allow auto-merge*). The project pages show the figures in the tab *Leistung*, the tiles show the status.

## Checks

```bash
tools/install_hugo.sh ~/.local/bin   # pinned, checksum-verified Hugo
tools/check.sh                       # build, site rules, Hugo pin, action pins, commit hygiene
```

CI runs the same checks, a secret scan (gitleaks) and builds the image. It smoke-tests the image as fruehlux runs it (non-root, read-only) and, on `main`, publishes it to `ghcr.io/attentionmatters-dev/sites` with the tags `sha-<commit>` and `main-<YYYYMMDDHHMMSS>-<short sha>`.

## Tools

Built with Claude Code.
