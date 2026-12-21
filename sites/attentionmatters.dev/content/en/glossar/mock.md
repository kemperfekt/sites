---
title: "Mock"
description: "What is a mock in tests? A fake service that returns fixed responses in tests instead of calling the real service."
match: ["Mock", "Mocks"]
sourceHash: "96993eed7bfbec80"
machineTranslated: true
---

A mock replaces a real service in a test with a dummy that returns fixed responses. This means tests run quickly, without network access and without cost, and they check the logic we actually own.

A mock is like a flight simulator. Pilots train every situation in it without risk, but the simulator can only do what its developers knew about the real aircraft. If the simulator does not know a particular quirk, the pilot only learns about it in the air.

That is exactly where the limit lies: a mock reflects what we think we know about an interface, not how it really behaves. Details such as a header that the real service expects differently only show up in an integration test or the first real run.

The analogy falls short in one respect: a mistake in a simulator costs nothing. In production, that is why there need to be safe defaults, so that an unknown error does no harm.
