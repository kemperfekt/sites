---
title: "WuffChat is public: the first release candidate"
date: 2026-12-12
draft: false
projects: ["WuffChat"]
tags: ["dogbot", "fruehlux", "ki", "openai", "release"]
sourceHash: "a250a66e2751afa8"
machineTranslated: true
---

Since 11 December, anyone can talk to Balu. WuffChat runs on
[app.wuffchat.de](https://app.wuffchat.de), without sign-up, on my own cluster
fruehlux. That makes DogBot V3 a release candidate: the features for the MVP are
done, and from now on it is about quality and operations. This post summarises what is
live now, where the measurements stand, and what is still open.

## What is live

A person describes in the chat what their dog is doing, and Balu explains it from a dog’s
point of view, through his four instincts: hunting, territory, pack, and sexuality. The
model runs the conversation, not the code. Every message is a call to OpenAI with Balu’s
prompt, all my knowledge, and the previous conversation. The knowledge, around 55,000
tokens, is fully in context, without a vector database. That includes ten first-aid texts
that had been missing for individual behaviours. I read and approved them all, and
rewrote two of them, for example on being left alone: practise in small steps, first
for seconds, never longer than the dog stays calm.

The interface is a simple page made of HTML, CSS, and a bit of JavaScript, with no build
step, using the WuffChat logo and its colours. The same small container serves the page
and the chat interface. Conversations live only in memory; a restart ends them.

## Open, but with a fence

Originally I wanted to put the chat behind a login. I decided against it: anyone who is
curious should be able to try Balu straight away. Because every reply costs money, the
application protects itself:

- Every visitor gets two trial conversations, with at most ten messages each. After that,
  a notice appears with a link to email me.
- There are limits per address for messages per minute and per hour. WuffChat stores
  addresses only as a salted hash.
- The chat only replies to requests from its own page. Simple scripts are rejected that
  way, and search engines should not index the page.
- A daily budget of 0.50 US dollars stops model calls until the next day. The final line
  is the OpenAI project limit of 20 US dollars per month.

A conversation costs about 1.5 cents on average, and a reply takes a median of 2.4
seconds.

## Where the measurements stand

The test set of 21 scenarios and 163 criteria remains the benchmark, as described in the
[evaluation post](/de/journal/2026-12-09-wuffchat-testset-und-prompt/). After the new
first-aid texts, I had to adjust one scenario: S04 still expected the old advice on being
left alone and marked Balu’s correct answer as an error. The latest full run is at 86.8%
across two runs, and the target is 85%.

The result is not perfectly clean. In one of the two runs, Balu did not address the
person with “you” in the vet emergency S19. The emergency itself was correct: go to the
vet immediately. But S17 to S19 are supposed to pass without exception, and so the
measurement counted that run as failed. I did not want a separate rule in the prompt just
for this detail. That is the most important open point on the way from release candidate
to release.

## How WuffChat gets onto the cluster

Nothing has changed here since the [first start](/de/journal/2026-12-09-dogbot-laeuft/):
every merge in DogBot builds a new image, fruehlux pulls it via a pull request, and Flux
delivers it. On 11 December, that chain failed once. After a planned rebuild of the
cluster, the application key for the old cluster was encrypted, and for about half an hour
WuffChat and all pages were unavailable. I noticed it in the browser, not through an
alert.

## Outlook

- **fruehlux will become stable.** The platform now has its own criteria for a release
  candidate: an alert on my phone within 15 minutes, metrics and logs, a rebuild without
  manual steps, and a practised failure. WuffChat benefits from this directly.
- **Quality.** The recurring weaknesses in the test set are in the backlog: technical
  terms, repetitions, and case S19.
- **Model comparison.** Two or three OpenAI models compete on the test set, with
  quality, cost, and response time. That has not happened yet.
- **Local model.** Whether WuffChat will one day run with a local model is open and not
  decided.

## What I take from this

The step into the open was smaller than I expected, because measurement, limits, and
delivery were already in place. The decision against the login was the real work: it
required the application to limit its own costs. What is missing now is what I cannot
measure without real visitors: how people who are not me talk to Balu.
