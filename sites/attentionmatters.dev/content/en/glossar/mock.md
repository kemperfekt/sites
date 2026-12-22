---
title: "Mock"
description: "What is a mock in tests? A simulated service that returns fixed responses in tests instead of calling the real service."
match: ["Mock", "Mocks"]
sourceHash: "e1f1cc81a7b2c16f"
machineTranslated: true
---

A mock replaces a real service in a test with a stand-in that returns fixed responses. That makes tests run quickly, without the network and without costs, and they check exactly your own logic.

A mock is like a flight simulator. Pilots can train every situation in it without danger, but the simulator can only do what its developers knew about the real aircraft. If the simulator does not know a particular quirk, the pilot only learns about it in the air.

That is exactly where the limit lies: a mock reflects what one thinks one knows about an interface, not how it really behaves. Details such as a header that the real service expects differently only show up in an integration test or the first real run.
