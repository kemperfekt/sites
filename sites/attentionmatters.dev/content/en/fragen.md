---
title: "Questions from practice"
description: "From problem to AI solution: clarify the value, test feasibility, measure quality, secure and operate it, steer AI agents and introduce it. With examples from my career and my own projects."
layout: "questions"
area: "home"
slug: "questions"
sourceHash: "29f7675a171beeb1"
machineTranslated: true
---

## Which problem is worth solving? {#nutzen}

Before I design a solution, I clarify which effort it should avoid or which decision it should improve. That includes the constraints and the question of how we will recognise success. The result is a description that means the same thing to the business and to engineering.

**An example:** For the replacement of a finance system I prepared a business case, which management approved. In klarflux the problem is smaller: a great many listings and little time to pick out the suitable ones. So code does everything that follows fixed rules, and a language model assesses the content. Which rules apply and whether I apply for a job is my decision.

An approved business case is a well-founded expectation, not yet proof that the benefit will follow. So far klarflux has a single user, and that is me.

- [klarflux: problem, approach, outcome]({{< relref "/klarflux" >}})
- [Why rules only apply once I have approved them (ADR-0008)](https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0008-human-approval-for-decisions.md)

## Does AI really help here, and which solution fits? {#machbarkeit}

Where fixed rules are enough, no language model is needed. Where content has to be assessed, a short experiment shows better than a long discussion whether a model does the job reliably enough. It needs a precise question, at least two options to compare and a fixed time frame.

**An example:** klarflux fetches listings with ordinary code and only asks the model where something has to be assessed. In WuffChat the open question was how the model gets to its knowledge: it can read everything with every answer or look up single entries. In two runs of 15 scenarios each, the results differed no more than they vary from run to run anyway. But reading everything answered in a median of just under two seconds instead of about 3.7 and needs less code. So we chose the simpler option.

This holds for a small knowledge base and depends on the model provider caching recurring input. If the knowledge grows considerably, we will ask the question again, and the threshold for that is already set.

- [Why the AI only assesses (ADR-0004)](https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0004-separate-retrieval-from-ai-assessment.md)
- [All the knowledge at once]({{< relref "/journal/2026-12-09-wuffchat-wissen-im-kontext" >}})
- [All measurements of the comparison (ADR-009)](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-009-knowledge-in-context.md)

## When can you rely on an AI? {#verlass}

When it is clear beforehand what a good answer is, and when it is measured regularly after that. Otherwise you only test your own gut feeling.

**An example:** For WuffChat we wrote the test cases first and the instructions for the model second. When instructions, knowledge or model change, we measure against the same cases again: at least 85 per cent of the criteria must be met and all critical cases must pass. On 9 December this succeeded for the first time, with 87.7 per cent across two full runs. In klarflux, a new check first ran along on trial and was measured against my own decisions before it was allowed to sort anything out.

Such figures hold for the defined criteria, not for every conceivable question. Spot checks by a person therefore remain necessary.

- [First the yardstick, then the prompt]({{< relref "/journal/2026-12-09-wuffchat-testset-und-prompt" >}})
- [First with the driving instructor, then on my own]({{< relref "/journal/2026-12-09-klarflux-no-gos" >}})
- [Current figures for WuffChat]({{< relref "/wuffchat#performance" >}})

## How are security and privacy part of it from the start? {#schutz}

By being part of the design and not the last check before launch. I ask early which data a solution really needs, what can go wrong and which decision a person has to make.

**An example:** A job listing can contain hidden instructions for the AI. klarflux treats such texts like letters from strangers: the model should read them but not obey them. The first attack test showed that our protection was not enough for that. After the correction, the model did not give the injected answer once in 14 runs. Privacy is part of the design too: personal application data does not go into the repository, and the test data is made up.

The risk is smaller, but not gone. My projects follow recognised standards; they are not certified. In a company, data flows, access rights and regulatory requirements have to be assessed anew.

- [Job adverts are foreign data]({{< relref "/journal/2026-12-09-klarflux-fremde-daten" >}})
- [Privacy from the first commit (ADR-0011)](https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0011-privacy-by-design.md)
- [Quality goals based on ISO/IEC 25010, using fruehlux as an example](https://github.com/kemperfekt/fruehlux/blob/main/docs/quality.md)

## How does a prototype become reliable operation? {#betrieb}

With clear criteria, little manual work and a plan for failure. A prototype shows that something works. Operation shows whether it still works tomorrow.

**An example:** In December my sites were unreachable for about half an hour because I had copied a value incorrectly by hand. We wrote down the cause and removed the manual step. Today I only start the rebuild, and the pipeline reports success only when all intended components are ready. Whether the applications stay reachable afterwards is measured separately, from outside.

fruehlux is my own laboratory on a single server, and the target for that is 99 per cent availability a month. In a company, the target depends on the consequences of an outage.

- [A key no one copies any more]({{< relref "/journal/2026-12-18-neuaufbau-ohne-handarbeit" >}})
- [When is a platform stable?]({{< relref "/journal/2026-12-12-wann-ist-eine-plattform-stabil" >}})
- [Current figures for fruehlux]({{< relref "/fruehlux#performance" >}})

## How do you stay in control when AI develops the software? {#kontrolle}

By designing the frame instead of reading every line. I define what is built, how I will recognise the result and which decisions I do not delegate.

**An example:** In fruehlux I approved every step myself at first. That made me the bottleneck, and I still could not judge many of the details. Today Claude writes the code, and every change goes through automated checks. If a change noticeably increases risks or costs, it has to be reported and waits for my decision.

Automated checks only find what they look for. This way of working has been tried in my laboratory, with one person and several AI agents. In a team, the question of who is responsible for what comes on top.

- [From craftsperson to architect]({{< relref "/journal/2026-12-04-architektenrolle" >}})
- [Who decides what (ADR-0013)](https://github.com/kemperfekt/fruehlux/blob/main/docs/architecture/adr/0013-owner-as-architect-agentic-delivery.md)

## How does a solution take hold in a company? {#einfuehrung}

A solution only has an effect once people work with it, and still do when the project team has left. For that, business, IT and management need to sit at one table early, and every step has to be understandable.

**An example:** When introducing cloud software at an international company, I agreed the goals with the customer. I supported the large offices in workshops on site until they could carry on independently. That approach became a guide, which the customer used to introduce the software in its smaller regional offices itself. So the introduction no longer depended on my team.

This example comes from my career. My laboratory projects show how I build and decide; they are not evidence of an introduction at a customer.

- [My professional experience]({{< relref "/ueber-mich#erfahrung" >}})
