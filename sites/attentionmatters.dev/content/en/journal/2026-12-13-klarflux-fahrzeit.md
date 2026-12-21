---
title: "Drive time instead of a place list"
description: "How klarflux 1.0.0-rc.2 filters jobs by driving time from home, using openrouteservice, and why the first real run failed on an Accept header."
date: 2026-12-13
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "release", "geocoding", "routing", "jobsuche"]
sourceHash: "975a9d848b82a4b2"
machineTranslated: true
---

## Context

A list of every place where I would work will never be finished. klarflux filters out jobs that require regular presence in a place that is not in my region, and until now that region was a list of places I maintained by hand. On 12 December, that meant a suitable job dropped out, about an hour away by car, simply because its place was missing from the list.

## Approach

Instead of listing places, I now set a maximum driving time by car. Straight-line distance would have worked without an API key, but it underestimates valleys and mountain roads, so I decided to use driving time. For that, we connected the hosted API from openrouteservice: geocoding turns a place name into coordinates, routing calculates the driving time. The decision to use the external service is documented in an {{< g "adr" >}}ADR{{< /g >}}, because it brings a new key and a new dependency with it.

The queries run in a separate step, and the result for each place ends up in a table. The actual check only reads this table and never calls the network, so it stays deterministic. Each place is queried only once, at most 100 new ones per run, and places that are already too far away in straight-line distance do not get a route at all. A place that klarflux does not know yet counts as unknown and never excludes anything.

The first real run looked up 100 places and routed not a single one. We had only tested with reconstructed responses ({{< g "mock" >}}mocks{{< /g >}}), because the service was not reachable from the development environment. A mock is like a flight simulator: it trains exactly what its developers knew about the real aircraft. The cause was a header: routing responds in GeoJSON (`application/geo+json`), but our client only asked for `application/json` via `Accept`, and the service rejects that combination. Since the client accepts both formats, the next run calculated 57 routes, and after the daily run on 13 December there were no places left open.

## Outcome

I no longer maintain a place list, and jobs nearby no longer drop out just because a village is missing. Because the unknown never excludes anything, the failed first run did not cost any jobs either: the places simply stayed unknown until the next run caught up. After the first run, a few dozen queries a day are enough.

With the driving time, version `1.0.0-rc.2` was released on 13 December, the second {{< g "release-candidate" >}}release candidate{{< /g >}}. It also bundles the two bug fixes from the [post about rc.1](/de/journal/2026-12-12-klarflux-release-candidate/): jobs from e-mail alerts get their text from the employer’s job board, and cut-off AI responses no longer cost whole batches. The daily run afterwards caught up with all open evaluations, without a single cut-off response.

In one respect, the flight simulator image falls short: a bug in the simulator costs nothing. Here, it could have cost jobs if the unknown were not treated as unknown by default.

**What I take from this:** mocks only test what we think we know about an API, and content negotiation via the `Accept` header is exactly the kind of detail that only an integration test against the real service reveals. If that is not possible, the first run needs a planned check based on counters in the log and a fail-safe default where an error does not filter anything out.
