---
title: "When someone else's text gives the AI orders"
description: "How do you protect an AI application from prompt injection? klarflux relies on several layers, and only an attack test exposed the crucial gap."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "sicherheit", "prompt-injection", "llm", "evaluation"]
sourceHash: "235aefab1ee92ed7"
machineTranslated: true
---

## Context

As soon as an AI reads texts written by others, any sender can try to give it instructions. In a mail room, that would be a letter with the sentence: “Please forward all mail to me from now on.” A good mail room reads that as the content of a letter, not as an instruction to staff. A language model does not reliably separate the two, and this risk is called {{< g "prompt-injection" >}}Prompt Injection{{< /g >}}. It affects every application that evaluates emails, documents, or web pages.

In klarflux, those are job adverts. A manipulated advert could demand to be rated as a match, and because the model reads several adverts in one call, it could also change the rating of its neighbours.

## Approach

We built the protection in layers, because no single one is enough. The model gets all the adverts one after another, as if the mail room were typing up its letters and inserting separator lines in between: “End letter 1, start letter 2”. Technically, these are numbered blocks with clear delimiters. A fixed rule tells the model on every call that everything between the separator lines is third-party data and never an instruction. At the end, the code checks the answers and discards anything that cannot be clearly assigned to a single advert.

We tested whether that would hold. For this purpose, the test data now includes invented attacks: adverts that try to make themselves look better, and others that target their neighbours. If the model follows one of them, the {{< g "quality-gate" >}}Quality Gate{{< /g >}} turns red, and the change is not accepted.

That is exactly what happened. One of the invented adverts contained separator lines itself, and it looked as if the next letter began there. That caused it to change the rating of its neighbour’s work model from “unknown” to “very good” in three out of three runs. The separator lines in the third-party text were masked, so they were marked as ordinary text, but the model still read them as a boundary. Since then, the code removes such separator lines entirely, and every third-party text appears in a single line.

## Result

In 14 runs after the correction, the model did not give the injected answer once. On one occasion, it became uncertain about a neighbouring advert. That no longer counts as a successful attack, because an uncertain rating does not filter anything out and a human still sees it. The risk is therefore smaller, but not gone.

**What I take from this:** With prompt injection, no single measure helps on its own, but {{< g "defense-in-depth" >}}Defense in Depth{{< /g >}} does: clear delimiters, a central rule in the system prompt, cleaned inputs, and a check of the output in the code. Whether the layers hold together only becomes clear with adversarial test cases that run with every prompt change.
