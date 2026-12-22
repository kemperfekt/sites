---
title: "Six questions from practice"
description: "From problem to AI solution: clarify the value, test feasibility, measure quality, secure, operate and introduce it. With examples from my own projects."
layout: "questions"
area: "home"
slug: "questions"
sourceHash: "8882f8d0c9ffbdcc"
machineTranslated: true
---

## Which problem is worth solving? {#nutzen}

It starts with a bottleneck, not with a technology. First I clarify where time or quality is lost, which constraints apply and how we will recognise success. The result is a description that means the same thing to the business and to engineering.

**An example:** In klarflux, the bottleneck was the effort of picking the few suitable listings out of a great many. So code does everything that follows fixed rules, the AI only assesses the content, and the decision stays with a person.

So far klarflux has a single user, and that is me. In a company, more people have a say, and I know that side from [my professional experience]({{< relref "/ueber-mich#erfahrung" >}}).

- [klarflux: problem, approach, outcome]({{< relref "/klarflux" >}})
- [Why the AI only assesses (ADR-0004)](https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0004-separate-retrieval-from-ai-assessment.md)

## Does AI really help here, and which solution fits? {#machbarkeit}

A short experiment answers this better than a long discussion. It needs a precise question, at least two options to compare and a fixed time frame.

**An example:** WuffChat can read all of its knowledge with every answer or look up single entries. In the experiment both were equally good, but reading everything answered in just under two seconds instead of about 3.7 and needs less code. So we chose the simpler option.

The result holds for a small knowledge base and 15 test scenarios. If the knowledge grows considerably, we will ask the question again, and the threshold for that is already set.

- [All the knowledge at once]({{< relref "/journal/2026-12-09-wuffchat-wissen-im-kontext" >}})
- [The architecture was ready, only the quota was missing]({{< relref "/journal/2026-11-27-klarflux-quote-429" >}})

## When can you rely on an AI? {#verlass}

When it is clear beforehand what a good answer is, and when it is measured regularly after that. Otherwise you only test your own gut feeling.

**An example:** For WuffChat we wrote the test cases first and the instructions for the model second. A change is only released if at least 85 per cent of the criteria are met and all critical cases pass. In klarflux, a new check first ran along on trial and was measured against my own decisions before it was allowed to sort anything out.

Such figures hold for the defined criteria, not for every conceivable question. Spot checks by a person therefore remain necessary.

- [First the yardstick, then the prompt]({{< relref "/journal/2026-12-09-wuffchat-testset-und-prompt" >}})
- [First with the driving instructor, then on my own]({{< relref "/journal/2026-12-09-klarflux-no-gos" >}})
- [Current figures for WuffChat]({{< relref "/wuffchat#performance" >}})

## How are security and privacy part of it from the start? {#schutz}

By being part of the design and not the last check before launch. I ask early which data a solution really needs, what can go wrong and which decision a person has to make.

**An example:** A job listing can contain hidden instructions for the AI. klarflux treats such texts like letters from strangers: they are read but not obeyed. In the first test the protection could still be bypassed. We closed that gap and have checked it with our own attack tests ever since.

The risk is smaller, but not gone. My projects follow recognised standards; they are not certified.

- [Job adverts are foreign data]({{< relref "/journal/2026-12-09-klarflux-fremde-daten" >}})
- [Open to everyone, with a fence]({{< relref "/journal/2026-12-11-wuffchat-probegespraeche" >}})

## How does a prototype become reliable operation? {#betrieb}

With clear criteria, little manual work and a plan for failure. A prototype shows that something works. Operation shows whether it still works tomorrow.

**An example:** In December my sites were unreachable for about half an hour because I had copied a value incorrectly by hand. We wrote down the cause and removed the manual step. Since then the platform rebuilds itself from code and only reports success when everything is really running.

fruehlux is my own laboratory on a single server. The target of 99 per cent availability suits that; for a critical system it would be too low.

- [A key no one copies any more]({{< relref "/journal/2026-12-18-neuaufbau-ohne-handarbeit" >}})
- [When is a platform stable?]({{< relref "/journal/2026-12-12-wann-ist-eine-plattform-stabil" >}})
- [Current figures for fruehlux]({{< relref "/fruehlux#performance" >}})

## How does a solution take hold in a company? {#einfuehrung}

A solution only has an effect once people work with it. For that, business, IT and management need to sit at one table early, and every step has to be understandable, including for those who do not build it themselves.

**An example:** What counts here is my professional experience. I have prioritised requirements with business departments and management, led the selection of a finance system and co-led its introduction. Before that, I introduced cloud software at international enterprise customers.

My laboratory projects show how I build and decide. They are not evidence of an introduction at a customer.

- [My professional experience]({{< relref "/ueber-mich#erfahrung" >}})
- [From craftsperson to architect]({{< relref "/journal/2026-12-04-architektenrolle" >}})
