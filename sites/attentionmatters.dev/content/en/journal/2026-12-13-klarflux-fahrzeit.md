---
title: "Travel time instead of a list of places"
description: "How klarflux 1.0.0-rc.2 filters jobs by driving time from home, with openrouteservice, and why the first real run failed because of an Accept header."
date: 2026-12-13
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "release", "geocoding", "routing", "jobsuche"]
sourceHash: "3e1801a3213f437b"
machineTranslated: true
---

## Context

A list of every place where I would work will never be finished. klarflux filters out jobs that require regular presence in a place that is not part of my region, and until now that region was a list of places I maintained by hand. On 12 December, a suitable job fell out for that reason, about an hour’s drive away, simply because its place was missing from the list.

## Approach

Instead of listing places, I now define a maximum driving time by car. Straight-line distance would have worked without an API key, but it underestimates valleys and mountain roads, so I chose driving time. For that, we connected the hosted openrouteservice API: geocoding turns a place name into coordinates, routing calculates the travel time. The decision to use the external service is documented in an {{< g "adr" >}}ADR{{< /g >}}, because it brings a new key and a new dependency with it.

The queries run in a separate step, and the result for each place ends up in a table. The actual check reads only that table and never calls the network, so that it remains deterministic. Each place is queried only once, at most 100 new ones per run, and places that are already too far away as the crow flies do not get a route at all. A place that klarflux does not know yet is treated as unclear and never rules anything out.

The first real run looked up 100 places and routed not a single one. We had only tested with reconstructed responses ({{< g "mock" >}}mocks{{< /g >}}), because the service was not reachable from the development environment. A mock is like a flight simulator: it trains exactly what its developers knew about the real aircraft. The cause was a header: routing responds in GeoJSON (`application/geo+json`), but our client requested only `application/json` via `Accept`, and the service rejects that combination. Since the client accepts both formats, the next run calculated 57 routes, and after the daily run on 13 December no place was left open.

## Result

I no longer maintain a list of places, and jobs nearby no longer slip through because one village is missing. Because the unknown never rules anything out, the failed first run did not cost any jobs either: the places simply stayed unclear until the next run caught up. After the first run, only a few dozen queries a day are needed.

With travel time, version `1.0.0-rc.2` was released on 13 December, the second {{< g "release-candidate" >}}release candidate{{< /g >}}. It also bundles the two bug fixes from the [post about rc.1](/de/journal/2026-12-12-klarflux-release-candidate/): jobs from email alerts get their text from the employer’s job board, and cut-off AI responses no longer cost entire batches. The daily run afterwards caught up with all open evaluations without a single cut-off response.

**What I take from this:** mocks only test what we think we know about an API, and content negotiation via the `Accept` header is exactly the kind of detail that only shows up in an integration test against the real service. If that is not possible, the first run needs a planned check using counters in the log and a fail-safe default where an error does not filter anything out.
