---
title: "How can you tell that you are talking to an AI?"
description: "How WuffChat implements and checks the transparency duty from Art. 50 of the EU AI Act: an AI notice in the chat, a test in the repository, and a black-box check in monitoring that looks every minute."
date: 2026-12-21
publishDate: 2026-12-23T00:00:00+01:00
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "eu-ai-act", "transparenz", "monitoring", "prometheus", "synthetic-monitoring"]
sourceHash: "60f23c902d257c3d"
machineTranslated: true
---

## Context

Anyone talking to a chatbot should know that there is no human on the other side. That is what the transparency duty in Art. 50 of the EU AI Act requires. With WuffChat, this is especially important, because Balu tells the story from a dog’s point of view and because it is sometimes about an animal’s health.

But a notice that is added once can disappear again just as easily, for example through a new version of the site. It is like the sign above the emergency exit: it is not enough that it was hanging there when we moved in; someone has to check regularly whether it is still there.

## Approach

First, we built the notice itself. Under the chat header, before the first message, it now says: “Balu is an AI and not a human. His answers do not replace a visit to the vet.” I approved the wording.

Then we checked in two places whether the sign was still hanging there. A test in the repository checks before every release that the published page contains the German sentence for “Balu is an AI” before the chat area. In production, a Blackbox Exporter, which looks at the site from the outside like a visitor, regularly loads the real page and searches for the same sentence. If it is missing for more than 30 minutes, an alert goes to my phone. This is called Synthetic Monitoring: a programme plays the visitor and checks what they would see.

In the first draft, the round took place every 15 minutes. But Prometheus, which stores the results, treats a metric as gone after five minutes without a new measurement. It is as if the entry in the inspection log were only valid for five minutes, while the round only comes every fifteen. In between, the log looks empty, and because the rule deliberately treats an empty log as an alert, it could have triggered even though the sign was hanging there. That is why the probe now checks every minute.

## Result

The notice is in the chat, and two checks keep it there: the test before release and the probe in production. Whether the notice is there is also part of WuffChat’s public metrics. The probe only loads the static page and does not start a conversation, so it does not count against visitors’ trial conversations either.

The notice can mainly disappear through a change in the code, and the test usually catches that already. The probe is the second safety net for everything that happens between the repository and production.

**What I take away from this:** a regulatory duty only becomes reliable when it is checked as a test and as Synthetic Monitoring. And if an alert rule treats missing data as an error, the probe has to run more often than Prometheus considers a metric current.
