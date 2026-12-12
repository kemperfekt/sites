---
title: "WuffChat is public: the first release candidate"
date: 2026-12-12
draft: false
projects: ["WuffChat"]
tags: ["dogbot", "fruehlux", "ki", "openai", "release"]
sourceHash: "2a37116895c29b56"
machineTranslated: true
---

Since 11 December, anyone can speak to Balu. WuffChat runs on
[app.wuffchat.de](https://app.wuffchat.de), with no sign-up, on my own cluster
fruehlux. That makes DogBot V3 a release candidate: the features for the MVP are
done, and from here on it is about quality and operations. This post sums up what is
live, where the measurement stands, and what is still open.

## What is live

A person describes in the chat what their dog is doing, and Balu explains it from a
dog’s point of view, through its four instincts: hunting, territory, pack and sexuality.
The model leads the conversation, not the code. Every message is a call to OpenAI with
Balu’s prompt, all my knowledge, and the previous conversation. The knowledge, around
55,000 tokens, is fully present in the context, without a vector database. That includes
ten first-aid texts that were missing for some behaviours. I read and approved them all,
and rewrote two of them, for example on staying alone: practise in small steps, first
for seconds, never longer than the dog stays calm.

The interface is a simple page made of HTML, CSS and a little JavaScript, with no build
step, using the WuffChat symbol and its colours. The same small container serves both the
page and the chat interface. Conversations live only in memory; a restart ends them.

## Open, but fenced in

Originally I wanted to put the chat behind a login. I decided against it: if someone is
curious, they should simply be able to try Balu. Because every reply costs money, the
application protects itself:

- Every visitor gets two trial conversations, with at most ten messages each. After that,
  a note appears with a link to email me.
- There are limits per address for messages per minute and per hour. WuffChat stores
  addresses only as a salted hash.
- The chat only responds to requests from its own page. Simple scripts are rejected this
  way, and search engines are not meant to index the page.
- A daily budget of 0.50 US dollars stops model calls until the next day. The last line
  of defence is the OpenAI project limit of 20 US dollars per month.

A conversation costs about 1.5 cents on average, and a reply takes 2.4 seconds at the
median.

## Where the measurement stands

The test set of 21 scenarios and 163 criteria remains the benchmark, as described in the
[post on evaluation](/de/journal/2026-12-09-wuffchat-testset-und-prompt/). After the new first-aid
texts, I had to adjust one scenario: S04 was still expecting the old advice on staying
alone and marked Balu’s correct answer as a failure. The latest full run is at 86.8%
across two runs; the target is 85%.

The result is not completely clean. In one of the two runs, Balu did not address the
person with “du” in the vet emergency S19. The emergency itself was right: get to the vet
immediately. But S17 to S19 are supposed to pass without exception, and so the measurement
marked that run as failed. I did not want a separate rule in the prompt just for this
detail. That is the most important open point on the way from release candidate to
release.

## How WuffChat gets onto the cluster

Nothing has changed there since the [first start](/de/journal/2026-12-09-dogbot-laeuft/):
every merge in DogBot builds a new image, fruehlux pulls it via pull request, and Flux
serves it. On 11 December, that chain failed once. After a planned rebuild of the
cluster, the application’s key for the old cluster was encrypted, and for about half an
hour WuffChat and all pages were unavailable. I noticed it in the browser, not through an
alarm.

## Outlook

- **fruehlux is becoming stable.** The platform now has its own criteria for a release
  candidate: an alarm on my phone within 15 minutes, metrics and logs, a rebuild without
  manual steps, and a practised incident. WuffChat benefits from that directly.
- **Quality.** The recurring weak spots in the test set are in the backlog: technical
  terms, repetitions, and case S19.
- **Model comparison.** Two to three OpenAI models compete against each other on the test
  set, with quality, costs and response time. That has not happened yet.
- **Local model.** Whether WuffChat will one day run on a local model is open and not
  decided.

## What I take from this

The step into the open was smaller than I had thought, because measurement, limits and
delivery were already in place. The decision against a login was the real work: it meant
the application had to limit its own costs. What is missing now is what I cannot measure
without real visitors: how people who are not me talk to Balu.
