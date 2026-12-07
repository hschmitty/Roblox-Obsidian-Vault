---
title: YT - Sell Developer Products with ProfileStore (Rileybytes)
date: 2026-12-06
tags: [dev-intelligence, youtube, monetization, data, processreceipt]
status: researched
---

A 38-minute scripting tutorial that builds a reusable developer-product system on ProfileStore:

- A table that maps each product ID to its grant function.
- A purchase prompt that only the server can trigger.
- A `ProcessReceipt` callback that grants exactly once.
- Confirmation against `profile.LastSavedData` before `PurchaseGranted` is returned.

It is the clearest walkthrough found of the edge cases that make receipts hard, and of the **"confirm it was saved, then grant"** pattern.

## Source

| Field | Value |
|---|---|
| Video | [Sell Developer Products EASILY with ProfileStore (Roblox Tutorial)](https://www.youtube.com/watch?v=8FIj3gmP5Ls) |
| Channel | Rileybytes (11.9K subscribers) |
| Published | 2025-01-31 |
| Views | 20,799 (2026-12-06) |
| Length | 38 min, 20 chapters |
| Transcript | Full auto-generated English captions read (8,025 words) |

## Why it was selected

Developer products are the main repeatable revenue source, and the receipt handler is where money and trust are lost. Few videos go past the basic `ProcessReceipt` example to the failure cases.

## Main techniques (timestamps)

- **01:12 Developer products vs game passes:**
  - Developer products can be bought again and again.
  - `ProcessReceipt` is mandatory, and it must return `PurchaseGranted` or `NotProcessedYet`.
- **02:58 Setup:** create products in the Creator Hub under Monetization, then Developer Products. Example: 100 gold for 100 Robux and 50 gems for 200 Robux.
- **03:48 Structure:**
  - A `ProductManager` module.
  - A `Products` table keyed by product ID. Each grant function receives `(receiptInfo, player, profile)`.
- **06:28 Prompting:**
  - The server checks that the product is in the table, then calls `MarketplaceService:PromptProductPurchase`.
  - The client fires one remote per product and **never sends the product ID**. He cites games exploited through limited-item drops.
- **11:16 Pitfall:** a ModuleScript does nothing until something requires it.
- **12:12 The edge cases:**
  - The player leaves before the grant.
  - The DataStore is down, or the grant was never saved.
  - Two servers run the callback for the same purchase.
  - Roblox never records your decision.
  - The callback may **yield as long as the server is alive**, and it fires again whenever the player joins, until it is resolved.
- **14:45 Wiring:** assign `MarketplaceService.ProcessReceipt = processReceipt`; it is a callback, not an event.
  - Player not in the game: return `NotProcessedYet`.
  - Otherwise wait for their profile to load.
- **18:16 `checkPurchaseIdAsync(profile, purchaseId, grantFn)`:**
  1. If the profile is not active, return `NotProcessedYet`.
  2. Create `PurchaseIdCache` in `profile.Data` if missing. It holds the last 100 IDs; trim the oldest.
  3. If the ID is not cached, `pcall(grantFn)`. On failure, warn and return `NotProcessedYet`. On success, add the ID to the cache.
  4. If the ID is in `profile.LastSavedData.PurchaseIdCache`, return `PurchaseGranted`.
  5. Otherwise, while the profile is active:
     - copy `LastSavedData` and call `profile:Save()`;
     - if `LastSavedData` is still unchanged, wait for `profile.OnAfterSave`;
     - if the ID is now saved, return `PurchaseGranted`;
     - otherwise wait about 10 s and repeat.
  6. If the session ends first, return `NotProcessedYet`.
- **22:00 Receipt fields worth using:** `CurrencySpent`, for a lifetime-spend stat, and `PlaceIdWherePurchased`, for per-place behavior.

## Key takeaways

1. **Never return `PurchaseGranted` until the grant is saved.** Confirm against saved data, not in-memory data.
2. **Make grants idempotent** with a capped cache of purchase IDs stored in the player's own save.
3. **Session locking** (ProfileStore or your own) stops two servers granting the same purchase.
4. **The server chooses which product to prompt.** Grant functions should still check that the purchase makes sense in context (for example, a revive only while dead).

## Practical applications (Roblox)

- Use the `Products` table pattern so that adding a product means one ID and one function.
- After the save is confirmed:
  - log `AnalyticsService:LogEconomyEvent` (Source, IAP) ([[YT - Tracking Funnel and Economy Events (Roblox Creators)]]);
  - show a celebration plus a "where it went" message ([[YT - Mobile UI UX for Roblox (Roblox Creators)]]).
- The full secure version, with code, is in [[Monetization Master Guide]].

## Weaknesses or outdated information

- It is part 2 and depends on part 1's DataManager setup.
- The client buttons use `MouseButton1Click`. `Activated` covers touch and gamepad too.
- There is no purchase feedback UI, no analytics, and no tests beyond two Studio test purchases.
- The "never send the product ID" advice is defense in depth. The real security boundary is the receipt handler and context checks, because a client can always prompt any product itself.

## How it improves our games

Clean the Party! already follows the core pattern without ProfileStore (code read, 2026-12-06):

- `PlayerData.luau` uses a custom session lock through `UpdateAsync`.
- `GrantReceipt` records the purchase ID in the same save as the grant. It returns `"retry"`, so the handler gives `NotProcessedYet`, if the save fails, and it rolls the grant back in memory.

**One gap found (Hypothesis, not reproduced):**

- `GrantReceipt` treats a purchase ID that is only **in memory** as `"already"`. If Roblox calls `ProcessReceipt` again while the first save is still yielding, the second call returns `PurchaseGranted` early.
- If that first save then fails, the rollback removes the grant, but Roblox already counts the purchase as granted.
- **Fix:** keep a set of in-flight purchase IDs, and answer `"already"` only for IDs present in the last successfully saved snapshot. This is the LastSavedData idea from the video.

## Scores (1–5)

Technical 5 · Practical 5 · Depth 4 · Credibility 4 · Modern 4 · Demonstrated results 2 · Unique 4 · Applicable 5 · **Total 33/40**

## References

- [Sell Developer Products EASILY with ProfileStore (Roblox Tutorial)](https://www.youtube.com/watch?v=8FIj3gmP5Ls) — YouTube tutorial · ProcessReceipt edge cases and LastSavedData confirmation
- Related vault notes: `11 LihFolk V2/04 Data and Persistence/Purchase Data and Receipts.md` · [[Data Saving and Player Profiles]] · [[Monetization Patterns]] · `11 LihFolk V2/03 Architecture and Networking/Server Authority and Validation.md`

Links: [[Top 20 Roblox Development Videos]] · [[Roblox Development Intelligence - Master Index]] · [[00 Home]]
