# sites

Landing pages of the Attention Matters brand family, built with [Hugo](https://gohugo.io/) and served from one small container image on [fruehlux](https://github.com/kemperfekt/fruehlux) (ADR-0020 there).

| Domain | Folder | State |
| --- | --- | --- |
| attentionmatters.dev | `sites/attentionmatters.dev/` | Live; homepage and journal, also hosts the legal texts for all domains |
| fruehlux.de | `sites/fruehlux.de/` | Project page |
| klarflux.de | `sites/klarflux.de/` | Project page |
| halokline.de | `sites/halokline.de/` | Project page |
| wuffchat.de | `sites/wuffchat.de/` | Project page with a button to the chat on app.wuffchat.de (ADR-0023 in fruehlux) |

A project page sets `project` in its `hugo.toml`. It lists the journal posts of that project from `sites/attentionmatters.dev/content/journal/` (mounted, not rendered) and links them to attentionmatters.dev; its legal links point there too.

## Layout

| Path | Content |
| --- | --- |
| `themes/attention-matters/` | Shared theme: design tokens, fonts (Fira Sans, Fira Code, SIL Open Font License, self-hosted), brand marks, layouts. Source of truth for the design is `docs/brand/` in the brand repository. |
| `sites/<domain>/` | One Hugo project per domain: `hugo.toml` (title, mark, accent, projects, menu) and `content/`. |
| `deploy/nginx.conf` | Serves each site by host name on port 8080; unknown hosts get 404; strict Content-Security-Policy. |
| `Dockerfile` | Builds every site with the pinned Hugo release, then copies them into an unprivileged nginx image. |
| `tools/` | Checks shared with the other projects (commit hygiene, pull request title, action pins, attribution removal) and the site checks. |

## Add a site

1. Copy `sites/attentionmatters.dev/` to `sites/<domain>/` and change `hugo.toml` and `content/`. The `mark` parameter picks the logo and accent colour.
2. Add the line `<domain> <domain>;` to the map in `deploy/nginx.conf`.
3. In fruehlux, add an `Ingress` for the host name to `apps/sites/`.

## Checks

```bash
tools/install_hugo.sh ~/.local/bin   # pinned, checksum-verified Hugo
tools/check.sh                       # build, site rules, Hugo pin, action pins, commit hygiene
```

CI runs the same checks, a secret scan (gitleaks) and builds the image. It smoke-tests the image as fruehlux runs it (non-root, read-only) and, on `main`, publishes it to `ghcr.io/kemperfekt/sites` with the tags `sha-<commit>` and `main-<YYYYMMDDHHMMSS>-<short sha>`.

## Tools

Built with Claude Code.
