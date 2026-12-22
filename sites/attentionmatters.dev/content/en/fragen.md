---
title: "Questions from practice"
description: "From the problem to an AI application: clarify the goal, test feasibility, prove quality and security, operate and introduce it. With examples from my career and my own applications."
layout: "questions"
area: "home"
slug: "questions"
sourceHash: "6ecd41adf0cf0426"
machineTranslated: true
---

## Which problem is worth solving? {#nutzen}

It starts with a shared goal. Everyone who is needed for success must have the same understanding of what is to be achieved, otherwise even the best solution will not work. Then we clarify together what stands in the way of that goal and solve it in an agile way: in small steps and always at the nearest bottleneck.

**An example:** A company wanted to replace its ageing finance software with an up-to-date cloud solution. But something else was more urgent at first: the old system was so slow that work suffered. First I fixed the performance problems of the old system, so that people could work again. After that I led the selection of the new finance software and co-led its introduction.

In klarflux the bottleneck was the time it takes to pick the suitable listings out of a great many. That is exactly where the application comes in.

**Where you can see this:**

- [klarflux: problem, approach, outcome]({{< relref "/klarflux" >}})
- [More about my role]({{< relref "/ueber-mich#erfahrung" >}})

## Does AI really help here, and which solution fits? {#machbarkeit}

Where fixed rules are enough, no language model is needed. klarflux recognises duplicate job listings by fixed rules. To assess the content it uses a language model. Which jobs I pursue is my decision.

Where content has to be assessed, a short experiment shows better than a long discussion whether a model does the job reliably enough. For such an experiment to be meaningful, it needs a clear question, comparable alternatives and a fixed time frame.

**An example:** In WuffChat the open question was how the model gets to its knowledge: it can read everything with every answer or look up single entries. With all the specialist knowledge in the context, WuffChat answered in a median of just under two seconds in both test runs. With looking up it took 3.5 to 3.7 seconds. The measured quality was similar. So we chose the simpler option, which also needs less code.

This holds for a small knowledge base. That the costs were similar too depended on the provider’s cache. If the knowledge grows considerably, we will ask the question again, and the threshold for that is already set.

**Where you can see this:**

- [Does an AI need to look up its knowledge?]({{< relref "/journal/2026-12-09-wuffchat-wissen-im-kontext" >}})
- [All measurements of the comparison (ADR-009)](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-009-knowledge-in-context.md)
- [Why the AI in klarflux only assesses (ADR-0004)](https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0004-separate-retrieval-from-ai-assessment.md)
- [Why a person decides in the end (ADR-0008)](https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0008-human-approval-for-decisions.md)

## When is an AI reliable and secure? {#verlass}

When it is clear beforehand what a good answer is, and when it is measured regularly after that. Otherwise you only test your own gut feeling.

**An example:** In WuffChat, a well-worded answer is not enough. If someone describes a veterinary emergency, the chat has to refer them to a vet. If that advice is missing, it fails the test.

For WuffChat we wrote the test cases first and the instructions for the model second. When instructions, knowledge or model change, we measure against the same cases again: at least 85 per cent of the criteria must be met and all critical cases must pass. On 9 December this succeeded for the first time, with 87.7 per cent across two full runs. We also sharpened the assessment criteria along the way.

Such figures hold for the defined criteria, not for every conceivable question. Spot checks by a person therefore remain necessary.

### Security and privacy {#schutz}

Security and privacy belong in the design and not in the last check before launch. In a regulated company I built up the IT outsourcing management from scratch and helped to shape the organisation it needed. I drafted and negotiated outsourcing contracts, defined KPIs and SLAs and followed up on whether they were met. MaRisk, BAIT and DORA were the regulatory framework of my work. With AI, too, legal requirements such as the AI Act and the GDPR and verifiable controls are part of the solution from the start.

My own applications follow the same idea. A job listing can contain hidden instructions for the AI. klarflux treats such texts like letters from strangers: the model should read them but not obey them. The first attack test showed that our protection was not enough for that. In the 14 test runs after the correction, the model did not follow any of the attacks tested. A residual risk remains. Personal application data does not go into the repository, and the test data is made up.

**Where you can see this:**

- [First the yardstick, then the prompt]({{< relref "/journal/2026-12-09-wuffchat-testset-und-prompt" >}})
- [Current figures for WuffChat]({{< relref "/wuffchat#performance" >}})
- [When someone else's text gives the AI orders]({{< relref "/journal/2026-12-09-klarflux-fremde-daten" >}})
- [Privacy from the first commit (ADR-0011)](https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0011-privacy-by-design.md)

## How does a prototype become stable operation? {#betrieb}

With clear criteria, little manual work and a plan for failure. A prototype shows that something works. Operation shows whether it still works tomorrow.

**An example:** In December my sites were unreachable for about half an hour because I had copied a value incorrectly by hand. We wrote down the cause and removed the manual step. The infrastructure and the deployment are described in code. The pipeline checks whether all intended components are ready. Whether the applications stay reachable afterwards is measured separately, from outside.

fruehlux runs on a single server, and the target for that is 99 per cent availability a month. In a company, the target depends on the consequences of an outage.

### Control when AI develops the software {#kontrolle}

Control comes from designing the frame instead of reading every line. I define what is built, how I will recognise the result and which decisions I do not delegate. Claude writes the code, and every change goes through automated checks. If a change noticeably increases risks or costs, it waits for my decision.

**Where you can see this:**

- [A key no one copies any more]({{< relref "/journal/2026-12-18-neuaufbau-ohne-handarbeit" >}})
- [Current figures for fruehlux]({{< relref "/fruehlux#performance" >}})
- [From craftsperson to architect]({{< relref "/journal/2026-12-04-architektenrolle" >}})
- [Who decides what (ADR-0013)](https://github.com/kemperfekt/fruehlux/blob/main/docs/architecture/adr/0013-owner-as-architect-agentic-delivery.md)

## How does a solution take hold in a company? {#einfuehrung}

I recognise success when people in the company experience the benefit of a solution in their daily work and its use spreads by itself as a result. For that, business, IT and management need to sit at one table early, and every step has to be understandable.

**An example:** When introducing cloud software at an international company, I set the goals together with the people responsible. I supported the large offices in workshops on site until they could carry on independently. That approach became a guide, which the company used to introduce the software in its smaller regional offices itself.

**Where you can see this:**

- [More about my role]({{< relref "/ueber-mich#erfahrung" >}})
