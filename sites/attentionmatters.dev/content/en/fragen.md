---
title: "Questions from practice"
seoTitle: "When does AI fit? Questions from practice"
description: "From the customer problem to software in operation: when AI fits, how to measure quality, how to handle security and responsibility, and how to introduce software in companies."
layout: "questions"
area: "home"
slug: "questions"
sourceHash: "648df8cc0769bebb"
machineTranslated: true
---

## How does a customer problem become the right software solution? {#nutzen}

Customers often describe their requirements in the form of a solution. I am interested in the problem behind it. With complex software products in particular, a shared understanding of the problem often opens up possibilities that neither the customer nor the software vendor had seen before.

This interface is where my professional strength lies: understanding people’s needs and the possibilities of technology, and developing a way to the goal from them together.

**Where you can see this:**

- [More about my role]({{< relref "/ueber-mich#erfahrung" >}})

## When is AI the right technology? {#machbarkeit}

An interesting architecture question is which tasks a language model should take on and which are better solved with classic methods. In klarflux, my application for automating the job search, data processing follows fixed rules, while a language model assesses the content.

The trade-off is worth making within an AI application, too. For my chatbot WuffChat I compared the targeted retrieval of specialist knowledge, similar to a RAG approach, with providing all the knowledge in the context. In the tests, the simpler architecture delivered comparable quality with a much shorter response time.

**Where you can see this:**

- [Does an AI need to look up its knowledge?]({{< relref "/journal/2026-12-09-wuffchat-wissen-im-kontext" >}})
- [All measurements of the comparison (ADR-009)](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-009-knowledge-in-context.md)
- [Why the AI in klarflux only assesses (ADR-0004)](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0004-separate-retrieval-from-ai-assessment.md)

### How can the quality of an AI application be measured? {#verlass}

An AI can deliver very good results and still miss essential information.

In klarflux, my workflow automation, I assess both the share of relevant hits (precision) and the completeness of the selection (recall). While good and bad hits can be judged directly, the missed ones need an independent sample.

These assessments make it possible to improve exactly those points in the AI process where the benefit of AI is decided.

**Where you can see this:**

- [Measuring what klarflux does not show]({{< relref "/journal/2026-12-16-klarflux-evaluation" >}})
- [Precision and recall in the glossary]({{< relref "/glossar/precision-und-recall" >}})
- [First the yardstick, then the prompt]({{< relref "/journal/2026-12-09-wuffchat-testset-und-prompt" >}})

## How can security and responsibility be ensured? {#schutz}

My work in the regulated financial sector taught me how closely architecture, organisational responsibility and regulatory requirements are connected.

Using AI brings further challenges. An AI agent can draw a wrong conclusion and then trigger a business process, although every technical component works without error.

In klarflux I therefore separate assessment, decision and action. The AI may, for example, propose new rules by which it assesses job postings. They only take effect after my approval. Actions with an effect on the outside world are reserved for people.

**Where you can see this:**

- [Why a person decides in the end (ADR-0008)](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0008-human-approval-for-decisions.md)
- [When someone else's text gives the AI orders]({{< relref "/journal/2026-12-09-klarflux-fremde-daten" >}})
- [Privacy from the first commit (ADR-0011)](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0011-privacy-by-design.md)

## How does a prototype become a reliably operated application? {#betrieb}

A working prototype says little about how reliably an application can be operated and developed further.

With fruehlux I have built a cloud platform based on Kubernetes, infrastructure as code and GitOps. Automated deployments make operation reproducible, and independent monitoring makes its state transparent.

**Where you can see this:**

- [A key no one copies any more]({{< relref "/journal/2026-12-18-neuaufbau-ohne-handarbeit" >}})
- [Who watches the watchers?]({{< relref "/journal/2026-12-20-wer-ueberwacht-die-ueberwachung" >}})
- [Current figures for fruehlux]({{< relref "/fruehlux#performance" >}})

### How is AI changing software development? {#kontrolle}

The more implementation work AI takes on, the more important architecture, specification and the verifiability of the results become.

At Attention Matters I therefore work on dividing these tasks among specialised agents. An architecture agent compares architecture decisions with their implementation. In a test environment of my own I also examine how an independent review agent with a different language model can detect errors in AI-generated code.

**Where you can see this:**

- [From craftsperson to architect]({{< relref "/journal/2026-12-04-architektenrolle" >}})
- [Who decides what (ADR-0013)](https://github.com/attentionmatters-dev/fruehlux/blob/main/docs/architecture/adr/0013-owner-as-architect-agentic-delivery.md)

## How does software succeed in a company? {#einfuehrung}

Bringing complex software to the customer successfully is the core of my professional work. Success means to me that the people at the customer reach their goals with the software. With SaaS in particular, this benefit also decides whether a customer stays with the vendor in the long term.

In the worldwide introduction of a SaaS platform at a global freight forwarder, a key challenge was winning the employees’ trust in the digitally prepared freight rates. That is why the regional branches checked and approved the rates before go-live. This made it possible to use the platform quickly and to reach the customer’s goal: international freight quotes in seconds instead of days.

**Where you can see this:**

- [More about my role]({{< relref "/ueber-mich#erfahrung" >}})
