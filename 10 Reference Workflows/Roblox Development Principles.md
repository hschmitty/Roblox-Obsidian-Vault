---
title: Roblox Development Principles
date: 2026-12-05
tags: [reference-workflows, principles, adapt-or-die]
status: researched
---

Short rules drawn from logged mistakes and working patterns. Each rule names the evidence behind it, so it can be checked or retired. Specific failures live in [[Agent Mistakes and Lessons]] and the project logs. This note keeps only the general rule. Add a rule only when a lesson applies beyond one project, and link its source entry. Hub: [[Development Intelligence System]].

## Process

1. **Reference before build.** Pick or have the user pick a benchmark before making any visual, UI or feel work, and get one sample approved before rolling it out. *Evidence:* the user rejected the first Clean the Party model pass (2026-12-05). The second pass started from reference boards and one sample the user approved, and was accepted for rollout.
2. **Done means seen.** A task is done only with named evidence: a screenshot, a video or a probe of the real instances. *Evidence:* M-003, M-008, CTP-018.
3. **Verify the symptom, not the setting.** Check what the player sees, not the property that should cause it. *Evidence:* M-011.
4. **A repeated mistake gets a mechanical check**, such as a lint, an audit script or an assert, not just another log entry. *Evidence:* emoji lint after M-009; `audit_upright` after CTP-045/046.
5. **Simulate numbers before tuning by feel.** Time-to-goal, refill rates and round lengths go in a script first. *Evidence:* CTP-052/053 were found only in playtest.
6. **One change, then measure.** Do not ship five tuning changes at once; you cannot tell which one worked.
7. **Count what arrived.** After any import or batch step, compare the result with the list before moving on. *Evidence:* CTP-059 (2 of 12 models arrived).

## Design

8. **The first 60 seconds decide the game.** A clear goal within 10 s, a first reward within the first minute, no text wall, no shop pop-up ([[Onboarding and First Session]], [[Roblox Discovery Algorithm and Metrics]]).
9. **One verb, done well, beats many systems done halfway** ([[Hit vs Average Roblox Games]], Observed).
10. **Every action gets feedback**: a sound, a visual and a number or motion. Silent actions read as slop.
11. **Scale to the avatar, not to real life.** *Evidence:* M-013.
12. **Fair monetization only.** Developer products inside the core loop, odds on paid random items, no fake urgency ([[Monetization Patterns]]).

## Technical

13. **The server decides; the client asks and draws.** Validate every remote on the server.
14. **Receipts grant and save before returning PurchaseGranted, and never grant twice.**
15. **Budget triangles by copies on screen**, not per model. *Evidence:* CTP-056.
16. **Measure before setting a cull or streaming radius.** *Evidence:* P-008.
17. **Clicks in Studio MCP come from GUI `AbsolutePosition`, never from screenshot pixels.** *Evidence:* M-004, CTP-022/026/038/060.

## References

- [[Agent Mistakes and Lessons]] — M- and P- entries · evidence for each rule
- [[Hit vs Average Roblox Games]] — benchmark patterns · design rules 8–10

Links: [[Reference Workflows MOC]] · [[Development Intelligence System]] · [[00 Home]]
