---
title: "Questions from practice"
description: "From problem to application with AI: define the goal, check feasibility, prove quality and safety, operate and roll out. With examples from my work and my own applications."
layout: "questions"
area: "home"
slug: "questions"
sourceHash: "781f2c8c5a41eb00"
machineTranslated: true
---

## Which problem is worth solving? {#nutzen}

It starts with a shared goal. Everyone needed for success must have the same understanding of what is to be achieved, otherwise even the best solution will not work. After that, we work together to clarify what is standing in the way of that goal. I work in an agile, goal-focused way: in small steps and always on the nearest bottleneck.

**An example:** A company wanted to replace its ageing finance software with a modern cloud solution. But something else was more urgent at first: the old system was so slow that work was suffering. So I first solved the performance problems so people could work again. After that, I chose the new solution and supported the replacement.

With klarflux, the bottleneck was the time needed to pick out the right listings from a very large number of adverts. So code does everything that follows fixed rules, and a language model judges the content. The decision remains with me.

**What this looks like:**

- [klarflux: problem, approach, outcome]({{< relref "/klarflux" >}})
- [My professional experience]({{< relref "/ueber-mich#erfahrung" >}})

## Does AI really help here, and which solution fits? {#machbarkeit}

Where fixed rules are enough, you do not need a language model. Where content has to be assessed, a short trial is better than a long discussion for clarifying whether a model can solve the task reliably enough. That needs a precise question, at least two approaches to compare, and a fixed time frame.

**An example:** With WuffChat, it was open how the model gets to its knowledge: it can either read everything with every answer, or look things up individually. In two runs with 15 scenarios each, the results did not differ more than they already varied from run to run. But reading along responded in a median time of just under two seconds instead of about 3.7 seconds, and it needs less code. So it became the simpler route.

That applies to a small knowledge base and depends on the model provider caching repeated inputs. If the knowledge grows significantly, we ask the question again, and the threshold for that is already set.

**What this looks like:**

- [Does an AI need to look up its knowledge?]({{< relref "/journal/2026-12-09-wuffchat-wissen-im-kontext" >}})
- [All measurement values for the comparison (ADR-009)](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-009-knowledge-in-context.md)
- [Why the AI in klarflux only judges (ADR-0004)](https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0004-separate-retrieval-from-ai-assessment.md)

## When is an AI reliable and safe? {#verlass}

When it is already clear what a good answer looks like, and when it is measured regularly afterwards. Otherwise, you are only checking your own gut feeling.

**An example:** For WuffChat, we first wrote the test cases and then the instructions to the model. If the instructions, knowledge or model change, we measure again against the same cases: at least 85 per cent of the criteria must be met and all critical cases must pass. On 9 December, that succeeded for the first time, with 87.7 per cent across two complete runs.

Such figures apply to the defined criteria and not to every conceivable question. Spot checks by a person are therefore still necessary.

### Security and data protection {#schutz}

Both belong in the design, not in the final check before launch. Anyone bringing software into a regulated company also needs to understand how such companies work. I learned that in detail: I built the IT governance for MaRisk, BAIT and DORA, in the organisation, the processes and the documents. I designed and negotiated outsourcing agreements, defined KPIs and SLAs, and tracked whether they were being met. When using AI, the AI Act and the GDPR are part of that too.

My own applications follow this idea as well. A job advert can contain hidden instructions for the AI. klarflux treats such texts like mail from strangers: the model should read them, but not follow them. The first penetration test showed that our protection was not enough. After the fix, the model did not produce the injected answer a single time in 14 runs. Personal application data does not go into the repository, and the test data is invented.

**What this looks like:**

- [First the benchmark, then the prompt]({{< relref "/journal/2026-12-09-wuffchat-testset-und-prompt" >}})
- [Current figures for WuffChat]({{< relref "/wuffchat#performance" >}})
- [When a foreign text gives the AI commands]({{< relref "/journal/2026-12-09-klarflux-fremde-daten" >}})
- [Data protection from the first commit (ADR-0011)](https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0011-privacy-by-design.md)

## How does a prototype become stable operations? {#betrieb}

With clear criteria, little manual work and a plan for failure. A prototype shows that something can be done. Operations show whether it will still work tomorrow.

**An example:** In December, my pages were unreachable for about half an hour because I had copied a value by hand incorrectly. We documented the cause and got rid of the manual step. Today I only start the rebuild, and the pipeline only reports success when all planned building blocks are ready. Whether the applications remain reachable afterwards, we measure separately from the outside.

fruehlux runs on a single server, and for that 99 per cent availability per month is the target. In a company, the target depends on the consequences of an outage.

### Control when AI develops the software {#kontrolle}

Control comes from shaping the framework rather than reading every line. I define what is built, how I recognise the result, and which decisions I do not delegate. Claude writes the code, and every change goes through automated checks. If a change increases risks or costs noticeably, it waits for my decision.

**What this looks like:**

- [A key no one copies any more]({{< relref "/journal/2026-12-18-neuaufbau-ohne-handarbeit" >}})
- [Current figures for fruehlux]({{< relref "/fruehlux#performance" >}})
- [From craftsman to architect]({{< relref "/journal/2026-12-04-architektenrolle" >}})
- [Who decides what (ADR-0013)](https://github.com/kemperfekt/fruehlux/blob/main/docs/architecture/adr/0013-owner-as-architect-agentic-delivery.md)

## How does a solution get accepted in the company? {#einfuehrung}

A solution only has an effect when people work with it, including after the project team is no longer there. For that, the business area, IT and management have to sit at the same table early on, and every step has to be understandable.

**An example:** When introducing cloud software in an internationally active company, I agreed the goals with the customer. I supported the larger offices in on-site workshops until they could continue independently. From this approach, a guide emerged that enabled the customer to introduce the software in its smaller regional offices on its own. So the rollout no longer depended on my team.

**What this looks like:**

- [My professional experience]({{< relref "/ueber-mich#erfahrung" >}})
