---
title: "Dead man’s switch"
description: "What is a dead man’s switch in monitoring? A signal that stops coming when the monitoring itself fails, and then triggers an alert."
match: ["Totmannschalter"]
sourceHash: "e82f3d1b4396234c"
machineTranslated: true
---

A dead man’s switch triggers an alert when a regular sign of life is missing. In monitoring, the monitoring system sends a signal to an external service every few minutes. If it doesn’t arrive, the service reports the failure.

The term comes from the locomotive. The driver has to confirm a pedal or button at short intervals. If the confirmation does not come, the train brakes itself because the driver can apparently no longer act.

That solves a basic problem of any monitoring: if it fails itself, it stays silent, and silence looks like a healthy system. The dead man’s switch reverses the logic and treats silence as an alert.

The image breaks down at one point: the driver confirms it himself. In monitoring, the signal has to come from the monitoring system; otherwise only the server reports in, and the monitoring on top of that can still fail.
