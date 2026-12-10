# sites

Landing pages of the Attention Matters brand family, built with [Hugo](https://gohugo.io/) and served from one small container image on [fruehlux](https://github.com/kemperfekt/fruehlux) (ADR-0019 there).

| Domain | Folder | State |
| --- | --- | --- |
| attentionmatters.dev | `sites/attentionmatters.dev/` | Draft, not live; also hosts the legal texts for all domains |
| klarflux.de | – | Planned |
| halokline.de | – | Planned |

`fruehlux.de` stays in the fruehlux repository; `wuffchat.de` is served by the DogBot project.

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
