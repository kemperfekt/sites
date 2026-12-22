---
title: "Dead man’s switch"
description: "What is a dead man’s switch in monitoring? A regular signal whose absence triggers an alarm when the monitoring itself fails."
match: ["Totmannschalter"]
sourceHash: "76fbd3cae00ff9aa"
machineTranslated: true
---

A dead man’s switch triggers an alarm when a regular heartbeat is missing. In monitoring, the monitoring system sends a signal to an external service every few minutes. If it does not arrive, the service reports the failure.

The term comes from the locomotive. The driver has to press a pedal or button at short intervals. If that does not happen, the train brakes on its own, because the driver is evidently no longer able to act.

This solves a basic problem in any monitoring: if the monitoring itself fails, it falls silent, and silence looks like a healthy system. The dead man’s switch reverses the logic and treats silence as an alarm.

What matters is that the signal comes from the monitoring itself. If only the server reports in, the monitoring running on it may still have stopped.
