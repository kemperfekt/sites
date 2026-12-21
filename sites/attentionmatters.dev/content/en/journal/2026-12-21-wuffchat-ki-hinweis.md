---
title: "How can you tell that you are talking to an AI?"
description: "How WuffChat meets the transparency duty in Art. 50 of the EU AI Act and checks it: an AI notice in the chat, a test in the repository, and a black-box probe in monitoring that looks every minute."
date: 2026-12-21
publishDate: 2026-12-23T00:00:00+01:00
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "eu-ai-act", "transparenz", "compliance", "monitoring", "prometheus", "synthetic-monitoring"]
sourceHash: "e84d932d16179b26"
machineTranslated: true
---

## Context

If you talk to a chatbot, you should know that there is no human on the other side. That is what the transparency duty in Art. 50 of the EU AI Act requires. At WuffChat, that is especially important, because Balu tells the story from a dog’s point of view, and because it sometimes involves an animal’s health.

A notice that is added once can also disappear again, for example through a new version of the site. It is like the sign at the fire exit: it is not enough that it was there when you moved in, someone has to check regularly that it is still there.

## Approach

First we built the notice itself. Under the chat heading, before the first message, it now says: “Balu is an AI and not a human. His answers are no substitute for a visit to the vet.” I approved the wording.

After that, we checked in two places whether the sign was still hanging there. A test in the repository checks before every release that the delivered page contains the sentence “Balu is an AI” before the chat area. In production, a Blackbox Exporter, which looks at the page from outside like a visitor, regularly loads the live site and looks for the same sentence. If it is missing for longer than 30 minutes, an alert goes to my phone. That is called Synthetic Monitoring: a programme plays the visitor and checks what they would see.

In the first draft, the check ran every 15 minutes. But Prometheus, which stores the results, treats a metric as gone after five minutes without a new measurement. In other words: the entry in the logbook is only valid for five minutes, but the check only comes every fifteen. In between, the logbook looks empty, and because the rule deliberately treats an empty logbook as an alert, it would have reported even if the sign was still there. That is why the probe now checks every minute.

## Outcome

The notice is in the chat, and two checks keep it there: the test before release and the probe in production. Whether the notice is there is also part of WuffChat’s public metrics. The probe only loads the static page and does not start a conversation, so it also does not count against visitors’ trial chats.

The notice can only disappear through a change in the code, and the test usually catches that at an early stage. The probe is the second safety net for everything that happens between the repository and production.

What I take away from this: a regulatory duty only becomes reliable when it is checked as a test and as Synthetic Monitoring. And if an alert rule treats missing data as an error, the probe has to run more often than Prometheus considers a metric to be current.
