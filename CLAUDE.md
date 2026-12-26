# CLAUDE.md

Guidance for Claude Code in this repository.

## Project

Static landing pages for the Attention Matters brand family (ADR-0020 in attentionmatters-dev/fruehlux). This repository builds and tests one container image; fruehlux runs it by GitOps.

## Hard rules

1. **No secrets and no personal data beyond what the owner approved for the pages.** The owner approved his full name and a portrait photo for the pages (photo since 2026-12-21, metadata stripped); address and phone number appear only on the imprint, from the approved legal texts in attentionmatters-dev/Attention-Matters (`docs/legal/`).
2. **No external requests from the pages.** No third-party scripts, fonts, embeds or cookies; fonts are self-hosted. The only script is our own page counter, which sends to our own domain (ADR in fruehlux). `tools/check_sites.py` enforces it.
3. **Design comes from the design system** in attentionmatters-dev/Attention-Matters (`docs/brand/`). Change tokens and marks there first, then copy them here.
4. **No tool attribution.** Do not add co-author trailers, session links or "generated with" footers to commits, pull requests, issues, comments or files. Tools are named once, in the README.
5. **Commit identity:** `attentionmatters-dev <206081446+attentionmatters-dev@users.noreply.github.com>`.
6. **No open weaknesses in public places.** This repository is public. Never write an open, unmitigated weakness with a concrete attack path (hosts, ports, users, credential handling, configuration gaps) into issues, pull requests, commits, comments or files. Track it privately in attentionmatters-dev/Attention-Matters and refer to it publicly only as "open risk, tracked privately". The hook `tools/public_write_guard.py` (copied from attentionmatters-dev/fruehlux, tested there) holds public writes with security terms for the owner's decision.

## Working agreement

- Talk to the owner in German. Code, docs, commits and page texts are in English.
- Page texts (start page, project pages, about) need the owner's approval, one item at a time, by multiple choice; do not invent page texts without that.
- Journal posts need no approval per post, unless a red flag applies: security details, private infrastructure, internal figures, private repository content, job search details, third parties, legal or regulatory claims. Then the pull request waits for the owner's merge, and the session names the flag in the chat. A check in CI matches the terms from the secret `SITES_RED_FLAGS` and fails on a hit until the owner adds the label `red-flag-ok`. Otherwise write posts from the pull requests, ADRs and documents of fruehlux, klarflux, dogbot and halokline (a change in this repository alone starts no post), and merge them in one pull request once checks are green. The owner marks passages afterwards.
- Glossary entries (`content/de/glossar/`) follow the journal rule: no approval per entry, written and checked by the same guide and red flags, spot checks by the owner afterwards. A new journal post that uses a term without an entry adds the entry in the same pull request.
- Write every page text and journal post by the tone-of-voice guide `docs/editorial/tone-of-voice.md` in the owner's private repository attentionmatters-dev/Attention-Matters, then check it against its questions in a separate step before it is shown or merged. The guide and the recipe `write-journal` are available only in the owner's editorial sessions. If they cannot be read, do not write or rework texts here and say so. Do not copy or quote them.
- Pages with `translate: false` are maintained by hand and released in exactly these words (the legal texts, for example). Do not edit, translate, link or remove them without the owner's request.
- One change per branch and pull request, Conventional Commits for commits and pull request titles; never push to `main` directly. The PR template asks for `Shared building blocks: none | aligned | deviation documented` and "Risks and side effects".
- Content changes and fixes with green checks merge automatically; a new domain, a change of the image or its security headers waits for the owner's merge.
- A page with `translate: false` (legal texts, texts released by the owner word for word) is kept by hand. No tool changes it, and adding, changing or removing one waits for the owner's merge.
- Run `tools/check.sh` before pushing.
