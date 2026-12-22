---
title: "Travel time instead of a list of places"
description: "How klarflux 1.0.0-rc.2 filters jobs by driving time from home, using openrouteservice, and why the first real run failed on an Accept header."
date: 2026-12-13
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "release", "geocoding", "routing", "jobsuche"]
sourceHash: "f51ded807e49eb36"
machineTranslated: true
---

## Context

A list of every place where I would work will never be finished. klarflux filters out jobs that require regular presence in a place outside my region, and until now that region was a place list I maintained by hand. On 12 December, that meant a suitable job within reach was ruled out simply because its place was missing from the list.

## Approach

Instead of listing places, I now define a maximum driving time by car. Straight-line distance would have worked without an API key, but it underestimates valleys and mountain roads, so I chose driving time. For this, we connected the hosted openrouteservice API: geocoding turns a place name into coordinates, routing calculates the driving time. The decision to use the external service is documented in an {{< g "adr" >}}ADR{{< /g >}}, because it brings a new key and a new dependency with it.

The requests run in a separate step, and the result for each place ends up in a table. The actual check only reads that table and never calls the network, so it stays deterministic. Each place is queried only once, at most 100 new ones per run, and places that are already clearly too far away even by straight line do not get a route at all. A place that klarflux does not yet know about counts as unknown and never excludes anything.

The first real run looked up 100 places and routed none of them. We had only tested with simulated responses ({{< g "mock" >}}mocks{{< /g >}}), because the service was not reachable from the development environment. A mock is like a flight simulator: it trains exactly what its developers knew about the real aircraft. The cause was a header: routing responds in GeoJSON (`application/geo+json`), but our client requested only `application/json` via `Accept`, and the service rejects that combination. Once the client accepted both formats, the next run calculated 57 routes, and after the daily run on 13 December no places were left open.

## Result

I no longer maintain a place list, and jobs nearby no longer get ruled out because a village is missing. Because unknown never excludes anything, the failed first run did not cost us any jobs either: the places simply stayed unknown until the next run caught them up. After the first run, a few dozen requests a day are enough.

Together with the driving time, version `1.0.0-rc.2` was released on 13 December, the second {{< g "release-candidate" >}}release candidate{{< /g >}}. It also bundles two changes from the [post about rc.1](/en/journal/2026-12-12-klarflux-release-candidate/): a new step that is meant to look for texts for jobs from email alerts, and the fix for truncated AI responses. The open assessments had already been caught up on 12 December, and the daily run on 13 December completed without a single truncated response.

**What I take from this:** mocks only test what we think we know about an API, and content negotiation via the `Accept` header is exactly the kind of detail that only an integration test against the real service reveals. If that is not possible, the first run needs a planned check based on counters in the log and a fail-safe default where an error filters nothing out.
