# Tone of voice

How texts on attentionmatters.dev are written: pages, project pages and journal posts. Texts are drafted with AI, so this guide exists to make them sound like the owner and not like a machine. It was derived from texts the owner wrote without AI, using only their form (structure, sentences, images, words), never their content, and was calibrated on three sample rewrites (2026-12-12).

The rules are in English; the examples are German, because the German pages are the source (the English ones are translated, see README).

## Priorities

1. **Be found.** Search terms, headings and the opening follow the keyword plan. Style must not make a page harder to find.
2. **Be right.** Only facts from the pull requests, ADRs and repositories; nothing embellished, no invented feelings.
3. **Sound like the owner.** Everything below.

## Every journal post gives the reader something

- A post is not an activity report. "What we did" alone is not a post.
- A post comes from one of these moments: a **difficulty** we overcame, a **breakthrough** or something special that worked, an **insight** that helps others. Without such a moment there is no post.
- Every post states its **value for the reader** explicitly: a tip, a lesson, something transferable. It closes with **"Was ich daraus mitnehme:"**, written factually, not colloquially, naming method and technique with their usual technical terms so that practitioners find the keywords that were really used.
  *Beispiel:* „Was ich daraus mitnehme: Ein Testset mit klaren Bewertungskriterien gehört vor die Prompt-Entwicklung, sonst misst die Evaluation nur das eigene Bauchgefühl.“

## Building bridges

The owner's core skill is translating: explaining technically complex matters in simple words, so that people with and without a technical background can talk to each other and decide. Texts show this in how they explain, not by claiming it. Readers are interested in technology but not necessarily trained in it; a CTO must find every statement correct.

1. **Context first:** which problem exists and why it matters. The technology comes after that.
2. **One carrying image** from a mechanism people know, kept through the whole text. It must be logical and technically correct, so that a CTO recognises it as right. Only where the image could mislead a reader about the technology, one sentence says where it limps; otherwise leave it out.
   *Beispiel:* „Das ist wie eine Alarmanlage am selben Stromkreis wie das Haus: Fällt der Strom aus, bleibt auch die Sirene stumm.“
3. **Technical terms stay in** and are placed by the explanation, not avoided.
4. **Simple, but not trivial.**
5. **Every post is a knowledge block:** it answers a question someone would search for, and the title says which.
6. **No cost reasons that sound like saving money.**
7. **Private infrastructure is not named,** only "separate infrastructure", without operating details.

## Short and simple

- Nobody reads long treatises: simple sentences, short paragraphs, short posts.
- A journal post tells **one** moment, not the whole story.
- **Length:** as short as problem, solution and effect allow. Aim for one to two minutes of reading, **at most 500 words**. Longer usually means more than one moment. (Starting value of 2026-12-12; raise it only if problems and solutions cannot be explained.)
- Clear about what it is about, but not loud like a tabloid.

## Headings

- **The topic is in the title**, so a reader can decide from the title alone whether to click.
- **A light hook:** one short sentence that makes people curious and stays simple.
- **No technical terms in the title**, or only people who already know the term will read on. The term goes early into the text, into `description` and into `tags` instead.
- **The list of titles tells the story.** On a project page the latest titles should show what happened in the last weeks.
  *Beispiel einer Liste:* „Das ganze Wissen passt in den Kopf“ · „Erst 85 Prozent, dann das Release“ · „WuffChat war zu höflich“
- No puns or riddle titles whose topic only the text reveals.

## Structure

- **Key sentence first.** Each section opens with its statement, the reasoning follows.
  *Beispiel:* „Ein Test ohne klares Ziel misst nichts. Deshalb haben wir zuerst festgelegt, was eine gute Antwort ist.“
- **Sequence instead of claims:** observation, consequence, decision, result.
- **If-then fork** for trade-offs.
  *Beispiel:* „Läuft die Prüfung bei jedem Commit, wird es teuer. Läuft sie nur vor dem Release, finden wir Fehler zu spät.“
- Journal posts keep the headings *Kontext*, *Vorgehen*, *Ergebnis*.

## Sentences

- **"Ich" and "wir" have fixed meanings.** "Ich" is what the owner does, notices, decides, approves or takes away („Bemerkt habe ich es an einer Zertifikatswarnung.“). "Wir" is the owner working with Claude: building, writing, analysing („Wir haben eine Prüfung gebaut.“).
- **Simple, but with flow.** No staccato of short sentences, or the reader has to restart after every full stop. Join thoughts that belong together („weil“, „deshalb“, „und dann“, „dabei“); mix short and medium sentences; at most one subordinate clause per sentence.
- **Unambiguous words.** Avoid verbs that can be misread: „WuffChat rät zu …“ sounds like guessing, write „empfiehlt“.
- Active voice: „Wir haben entschieden“, not „Es wurde entschieden“.
- **A colon to sharpen** a point. *Beispiel:* „Schnell, günstig und nachvollziehbar: ein Deployment ohne Handarbeit.“
- Groups of three for qualities and goals, at most once per section.

## Words and images

- **Own images** from nature, sport and craft; one fitting image rather than three adjectives. *Beispiel:* „Aus einer ersten Spur wurde ein Weg, den andere mitgehen können.“
- Words that belong to the owner: zugegebenermaßen, im Nachhinein, mitunter, gleichwohl, recht.
- **Technical terms as the industry uses them** (Review, ADR, Spike, Quality Gate, RAG, GitOps), not germanised. A short half-sentence explains a term the first time.
- Spellings: fruehlux, klarflux, halokline, WuffChat.

## Tone

- **Honest rather than shiny.** Name what was hard or did not work.
- **Dry self-irony**, sparingly, in brackets or a short afterthought. *Beispiel:* „Der erste Entwurf war schnell fertig (und genauso schnell wieder verworfen).“

## Never (sounds like AI or a job application)

- Superlatives and stock phrases: „ideal“, „maßgeblich“, „spannend“, „nahtlos“, „revolutionär“, „in der heutigen Zeit“, „Reise“.
- Chains of rhetorical questions as an opening.
- Staccato and advertising aphorisms.
- Dashes as a stylistic device; exclamation marks.
- Bullet lists where two sentences would do.
- Marketing buzzwords („Game Changer“, „next level“); real technical terms are fine.

## Red flags

Journal posts and page texts are published without approval per post, unless one of these red flags applies. Then the pull request waits for the owner's merge, and the session names the flag (by number) in the chat.

1. **Security:** open weaknesses, attack paths, host names, IP addresses, ports, user names, details of keys and credentials.
2. **Private infrastructure:** the owner's own devices and home network, and how they are operated.
3. **Internal figures:** costs, budgets, contracts and figures not released as public outcome figures.
4. **Private repository:** content from the private umbrella repository, and the software factory until it is published.
5. **Job search:** employers, postings, quotas, salaries.
6. **Third parties:** names or data of other people, criticism of companies.
7. **Legal and regulatory claims:** "compliant" or "certified" (write "following" or "in line with"), health promises, images or quotes from others.

The check `tools/check_red_flags.py` matches changed German content against terms from the secret `SITES_RED_FLAGS` and fails on a hit until the owner sets the label `red-flag-ok`. The terms are never stored in this repository or written in the chat. The check finds words, not meaning: the session still judges every text against the list.

## Writing and checking

Writing and checking are two separate steps. After a text is written, a separate pass checks it against these questions before the owner sees it:

1. Does a journal post tell a difficulty, a breakthrough or an insight, and is its value for the reader stated explicitly?
2. Is the topic clear from the title, without a technical term, and does the title make people curious? Is the term early in the text and in `description`?
3. Is it short enough (one moment, at most 500 words)?
4. Does every section open with its key sentence?
5. Is there at least one own image instead of a stock phrase?
6. Is any word from *Never* in it?
7. Does it read with flow, without staccato? Could the owner read every sentence aloud without stumbling?
8. Are "ich" and "wir" used as defined?
9. Are search terms and headings still easy to find?
10. Does the post open with the context, carry one image that is logical and technically correct, and, only where the image could mislead, say where it limps?
11. Does it name private infrastructure or justify a choice by saving money?
12. Does any red flag apply? Then the pull request waits for the owner.

## Calibration

The owner marks passages that do not sound like him. Each mark becomes a rule or a *Never* entry here, with its date.

| Date | Passage (described neutrally) | Rule |
| --- | --- | --- |
| 2026-12-12 | Sample rewrite too choppy | Flow over brevity; join sentences |
| 2026-12-12 | „rät“ read as „errät“ | Unambiguous verbs: „empfiehlt“ |
| 2026-12-12 | Takeaway too colloquial | Factual takeaway naming method and technique |
| 2026-12-12 | "ich" and "wir" mixed | Fixed meanings of "ich" and "wir" |
| 2026-12-12 | Technical term in the title | Title without technical term, light hook |
| 2026-12-12 | „Tempo des Fachs“ sounded old-fashioned | Current words: „Entwicklung der KI“, not dated phrases |
| 2026-12-12 | „neue berufliche Perspektive suchen“ sounded dependent | Job search in active, confident words: „Ich will zur richtigen Zeit mit den richtigen Leuten am richtigen Ort sein.“ |
| 2026-12-21 | Image of a guard asleep in the building he guards was illogical | The carrying image must be logical; alarm system on the same circuit works |
| 2026-12-21 | Choice justified by a small monthly saving sounded stingy | No cost reasons that sound like saving money |
| 2026-12-21 | Private home device named with operating details | Name only "separate infrastructure" |
| 2026-12-21 | Title halfway between technique and image felt clumsy | Title either names the image or stays close to the technique, not in between |
| 2026-12-21 | A sentence on where the image limps in every post read like a formula | Only where the image could mislead; never announce the image or its limits in intros |
