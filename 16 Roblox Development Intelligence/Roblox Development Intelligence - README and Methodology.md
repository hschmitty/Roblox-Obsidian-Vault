---
title: Roblox Development Intelligence - README and Methodology
date: 2026-12-07
tags: [dev-intelligence, methodology, readme]
status: researched
---

# Roblox Development Intelligence - README and Methodology

What this section is, how it was built, how far each source can be trusted, what could not be done, and how to keep it current. Start at [[Roblox Development Intelligence - Master Index]].

## 1. Purpose

Turn the best available Roblox development knowledge into guides, checklists and a scorecard that make our games measurably better. Everything is wired into the existing vault rather than built as a second system. The guiding rule is **adapt or die**: every failure becomes a lesson, and a lesson that repeats becomes a mechanical check ([[Agent Mistakes and Lessons]]).

## 2. Structure, and how the brief's suggested folders map onto the vault

The brief suggested 12 folders. Most of their topics already had good notes in the vault, so this section holds only the new research and the guides, and it links to the existing notes instead of copying them.

| Suggested folder | Where it lives | Notes |
|---|---|---|
| 00 Master Index | [[Roblox Development Intelligence - Master Index]] | One index note |
| 01 YouTube Research (Top 20, Creator Analysis, Tutorial Comparisons) | `01 YouTube Research/` | [[Top 20 Roblox Development Videos]] includes the creators table; [[YouTube Tutorial Comparisons]] |
| 02 Monetization (passes, products, economy, pricing psychology, revenue) | `03 Monetization Research/` and [[Monetization Master Guide]] | Plus the existing [[Monetization Patterns]] and [[Shop and Monetization UI]] |
| 03 UI UX UFX | [[UI UX and UFX Master Guide]] | Depth stays in `04 UI and GUI`, `07 VFX`, `05 Animation and Cutscenes` and `06 SFX and Audio` |
| 04 Hooks & Retention | [[Hooks Retention and Replayability Master Guide]] | Depth stays in `02 Game Design` |
| 05 Models & Assets | [[Modeling and Asset Pipeline Master Guide]] | Depth stays in `03 3D Assets and Models` |
| 06 Roblox Engineering | [[Roblox Engineering Guide]] | Depth stays in `08 Coding` |
| 07 Game Design (loops, progression, social, difficulty, analysis) | `06 Gameplay Loop Concepts/` | Plus `02 Game Design` and `13 Market Research`. Difficulty tuning has no dedicated note yet (gap) |
| 08 GitHub Repositories | `02 GitHub Research/` | [[Roblox GitHub Repository Evaluations]] |
| 09 Lessons Learned | [[Agent Mistakes and Lessons]] (extended) and `05 Discoveries/` | The existing adapt-or-die log, rather than a duplicate |
| 10 Development Checklists | `07 Quality Scorecard/` | [[Development Checklists]] and [[Roblox Game Quality Scorecard]] |
| 11 Actionable Game Improvements | [[Clean the Party - Research-Backed Improvements]] | Project notes stay in the project folder (`14 Clean the Party`) |

## 3. Methods

### YouTube (Phase 2)

1. **Search and metadata.** yt-dlp search and channel listing produced about 50 candidates. Metadata (title, channel, date, views, length) was fetched without downloading any video.
2. **Ranking.** Each video was scored on the 8 criteria from the brief (technical quality, practical usefulness, depth, credibility, modern relevance, demonstrated results, uniqueness, applicability), 1–5 each, so 40 points in total. Ties were broken by applicability, then credibility, then modernity. Views were not a criterion: the top 5 by score average about 37K views, the bottom 5 about 147K.
3. **Analysis.** Each video was analyzed from its full caption transcript, with timestamps, and every note states what could not be checked.
4. **Copyright.** Transcripts are kept outside the vault (`C:\Users\Hayde\Roblox-Dev-Research\transcripts`). Notes paraphrase, with at most one short quote per source.

### GitHub (Phase 3)

1. **Metadata.** Unauthenticated REST metadata (`gh_meta.py`): stars, activity, license, releases. Repos were scored /100 against a written rubric.
2. **Inspection, not execution.** Only high-value repos were shallow-cloned and checked by:
   - a red-flag grep for install scripts and network calls;
   - reading key sources;
   - a Rojo build of 31 library modules into a test place.

   No downloaded binary or install script was run.

### Market data (Phase 4)

Read-only queries on the third-party trend-tracker database through `Roblox-Market-Intel` ([[Market Intel Infrastructure]]). Pass names and prices are public, observed data. Developer products, sales and revenue are invisible and are never estimated without a label. The script is `C:\Users\Hayde\Roblox-Dev-Research\tools\pass_analysis.py`.

### Code reading (Phase 12)

Clean the Party's source was read in place to apply the guides by genre fit. Nothing was changed in the project or in Studio.

## 4. Evidence labels used across the section

| Label | Meaning |
|---|---|
| **Official** | Roblox documentation or Roblox staff |
| **Observed** | Measured in public data |
| **Source** / **Source-backed** | A named creator or library, with a vault note |
| **Tested** | Run this session (for example the Rojo build) |
| *Analysis* | Our reading of the evidence |
| *Hypothesis* | Not tested; must be checked before acting |
| **Pending** | No evidence yet |

These match [[Roblox Quality Standard]] and [[Evidence and Quality Review]].

## 5. What could not be done (honest limits)

- **Two videos were not analyzed:**
  - "Mastering Monetization: Lessons from Top Creators" (RDC 2026);
  - a creator video claiming $119,300 a month.

  Caption downloads returned HTTP 429 (rate limited) on three attempts across the session. The limit was not worked around, so the ranking holds 18 analyzed videos, and those two slots stay marked as pending in [[Top 20 Roblox Development Videos]].
- **Six repos were not fetched** because GitHub's unauthenticated rate limit ran out: Iris, TopbarPlus, spr, creator-docs, Roblox-Client-Tracker and the Roblox Blender plugin. They are listed in [[Roblox GitHub Repository Evaluations]].
- **No runtime library tests.** Libraries were inspected and built into a test place but not run in Studio, because that would have changed the user's open place without confirmation.
- **No private data.** No revenue, conversion or retention figures for other games were used or estimated.
- **The code in the guides is untested as written.** Each code block says so, and each guide lists the tests to run first.

## 6. Deliverables (Phase 13 checklist)

| Deliverable | Status | Where |
|---|---|---|
| Section and index | Done | [[Roblox Development Intelligence - Master Index]] |
| Top 20 videos, scored and analyzed | 18 of 20 analyzed; 2 blocked by rate limits | [[Top 20 Roblox Development Videos]] |
| Tutorial comparisons | Done | [[YouTube Tutorial Comparisons]] |
| GitHub repos, scored /100 and inspected | 32 scored, 5 cloned and inspected, 6 not fetched | [[Roblox GitHub Repository Evaluations]] |
| Monetization research and master guide with secure receipt code | Done (code untested) | [[Game Pass Market Analysis 2026-12]], [[Monetization Master Guide]] |
| UI/UX/UFX guide | Done | [[UI UX and UFX Master Guide]] |
| Hooks, retention and replayability guide, plus loop library | Done | [[Hooks Retention and Replayability Master Guide]], [[Original Gameplay Loop Concepts]] |
| Modeling and asset pipeline guide, with asset-quality checklist | Done | [[Modeling and Asset Pipeline Master Guide]] |
| Engineering guide | Done | [[Roblox Engineering Guide]] |
| Development workflow guide | Done | [[Game Development Workflow Master Guide]] |
| Discoveries in the 11-field format | 13 recorded | [[Roblox Development Discoveries 2026-12]] |
| Adapt-or-die lessons | Extended | [[Agent Mistakes and Lessons]] |
| 100-point scorecard and checklists | Done (status untested) | [[Roblox Game Quality Scorecard]], [[Development Checklists]] |
| Applied to Clean the Party | Recommendations only, none applied | [[Clean the Party - Research-Backed Improvements]] |

## 7. Duplicate check

Before each note was written, the vault was searched (`kb.py search`, folder listings), and existing notes were extended or linked instead of copied:

- **Monetization.** [[Monetization Patterns]] keeps the pattern catalog and policy detail. The master guide links to it, and both notes now link to each other.
- **Market data.** [[Top Games Analysis 2026-12]] keeps its tables. A note there now points to the pass analysis and flags that its pass counts include off-sale passes.
- **Coding stubs.** The `08 Coding` stubs (Open Source Libraries, Project Architecture and Frameworks, Code Performance and Optimization) were filled in place rather than given new twins.
- **Concepts.** The existing 12 scored concepts and the niche concepts are indexed in the loop library, not rewritten.
- **Lessons.** Lessons go into the existing [[Agent Mistakes and Lessons]], not a new adapt-or-die note.
- **Read-only LihFolk notes.** LihFolk V2 notes are referenced by path, never linked or edited.

## 8. Keeping it current

- **Videos.** Re-run the video search each quarter. Retry the two blocked transcripts first.
- **Repos.** Re-score after major releases (Rojo, Wally or pesde, ProfileStore). Fetch the six missing repos when the rate limit allows.
- **Market data.** Re-run `pass_analysis.py` monthly, and compare price points and pass types against this month's numbers.
- **Scorecard.** Re-score each project at every milestone. Change `status` from `untested` to `verified` after two scorings agree with real playtests.
- **Checks.** After any change, run `python _tools/vault.py check` and `python _tools/build_plugins.py` in the vault, then commit.

## References

- [Sirrseals03/roblox-trend-tracker](https://github.com/Sirrseals03/roblox-trend-tracker): third-party market dataset.

Links: [[Roblox Development Intelligence - Master Index]] · [[Development Intelligence System]] · [[00 Home]]
