# sites

Landing pages of the Attention Matters brand family, built with [Hugo](https://gohugo.io/) and served from one small container image on [fruehlux](https://github.com/kemperfekt/fruehlux) (ADR-0020 there).

| Address | Source | State |
| --- | --- | --- |
| attentionmatters.dev | `sites/attentionmatters.dev/` | Live; homepage and journal, also hosts the legal texts for all domains |
| attentionmatters.dev/fruehlux/ | `sites/attentionmatters.dev/content/fruehlux.md` | Project page |
| attentionmatters.dev/klarflux/ | `sites/attentionmatters.dev/content/klarflux.md` | Project page |
| attentionmatters.dev/halokline/ | `sites/attentionmatters.dev/content/halokline.md` | Project page |
| attentionmatters.dev/wuffchat/ | `sites/attentionmatters.dev/content/wuffchat.md` | Project page; a button to the chat on app.wuffchat.de follows once the chat runs there |

The project pages live under their own path on attentionmatters.dev (ADR-0024 in fruehlux). The project domains fruehlux.de, klarflux.de, halokline.de and wuffchat.de redirect there permanently; fruehlux answers those redirects, this image does not serve them.

A project page is a content file with `layout: "project-page"` and the front matter `mark`, `project`, `outcome`, `repo`, `story` and, optionally, `cta`. It lists the newest five journal posts of its project.

## Layout

| Path | Content |
| --- | --- |
| `themes/attention-matters/` | Shared theme: design tokens, fonts (Fira Sans, Fira Code, SIL Open Font License, self-hosted), brand marks, layouts. Source of truth for the design is `docs/brand/` in the brand repository. |
| `sites/<domain>/` | One Hugo project per domain: `hugo.toml` (title, mark, accent, projects, menu) and `content/`. |
| `deploy/nginx.conf` | Serves each site by host name on port 8080; unknown hosts get 404; strict Content-Security-Policy. |
| `Dockerfile` | Builds every site with the pinned Hugo release, then copies them into an unprivileged nginx image. |
| `tools/` | Checks shared with the other projects (commit hygiene, pull request title, action pins, attribution removal) and the site checks. |

## Add a project page

1. Copy `sites/attentionmatters.dev/content/fruehlux.md` to `<project>.md` and change its front matter and texts. `mark` picks the logo and accent colour; add the mark to `themes/attention-matters/assets/marks/` and its favicon to `static/favicons/`.
2. Add a tile to `params.projects` in `sites/attentionmatters.dev/hugo.toml` with `url = "/<project>/"`.
3. If the project has its own domain, add a redirect to the page in fruehlux (`apps/redirects/`).

A site on its own domain (a folder under `sites/`, a line in the map in `deploy/nginx.conf`, an `Ingress` in fruehlux) is for a product that is more than a project page.

## Checks

```bash
tools/install_hugo.sh ~/.local/bin   # pinned, checksum-verified Hugo
tools/check.sh                       # build, site rules, Hugo pin, action pins, commit hygiene
```

CI runs the same checks, a secret scan (gitleaks) and builds the image. It smoke-tests the image as fruehlux runs it (non-root, read-only) and, on `main`, publishes it to `ghcr.io/kemperfekt/sites` with the tags `sha-<commit>` and `main-<YYYYMMDDHHMMSS>-<short sha>`.

## Tools

Built with Claude Code.
