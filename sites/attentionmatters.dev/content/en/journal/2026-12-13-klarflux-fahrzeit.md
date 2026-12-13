---
title: "Travel time instead of a list of places, and not a single route on the first run"
description: "How klarflux 1.0.0-rc.2 filters jobs by driving time from home with openrouteservice, and why the first real run failed on an Accept header."
date: 2026-12-13
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "release", "geocoding", "routing", "jobsuche"]
sourceHash: "094b4f44d9f9eec6"
machineTranslated: true
---

## Context

A list of every place where I would work will never be finished. klarflux filters out jobs that require regular presence in a place that is not in my region, and until now that region had been a list of places I maintained by hand. On 12 December, that meant a suitable job about an hour from home was filtered out simply because its place was missing from the list.

## Approach

Instead of listing places, I now set a maximum driving time. Straight-line distance would have worked without an API key, but it underestimates valleys and mountain roads, so I opted for driving time. For this, we connected the hosted API from openrouteservice: geocoding turns a place name into coordinates, routing calculates the driving time. The decision to use the external service is documented in an ADR, because it brings a new key and a new dependency with it.

The queries run in a separate step, and the result for each place is stored in a table. The actual check only reads this table and never calls the network, so it stays deterministic. Each place is queried only once, with at most 100 new ones per run, and places that are already too far away in straight-line distance do not get a route at all. A place that klarflux does not yet know is treated as unclear and never excludes anything.

The first real run looked up 100 places and routed none of them. We had only tested with mocked responses, because the service was not reachable from the development environment. The cause was a header: routing responds in GeoJSON (`application/geo+json`), but our client requested only `application/json` via `Accept`, and the service rejects that combination. Since the client accepts both formats now, the next run calculated 57 routes, and after the daily run on 13 December nothing was left unresolved.

## Result

I no longer maintain a list of places, and jobs nearby no longer get filtered out because a village is missing. Because unknowns never exclude anything, the failed first run did not cost us any jobs either: the places simply stayed unclear until the next run caught them up. The service costs nothing on the free plan, and after the first run a few dozen queries a day are enough.

With the driving time in place, version `1.0.0-rc.2` was released on 13 December, the second release candidate. It also bundles the two bug fixes from the [post on rc.1](/de/journal/2026-12-12-klarflux-release-candidate/): jobs from email alerts now get their text from the employer’s job board, and truncated AI responses no longer cost whole batches. The daily run afterwards caught up all open evaluations, without a single truncated response.

**What I take from this:** Mocks only test what we believe we know about an API, and content negotiation via the `Accept` header is exactly the kind of detail that only an integration test against the real service will show. If that is not possible, the first run needs a planned check using counters in the log and a fail-safe default where an error filters nothing out.
