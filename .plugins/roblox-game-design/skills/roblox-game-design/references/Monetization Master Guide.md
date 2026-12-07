---
title: Monetization Master Guide
date: 2026-12-06
tags: [monetization, master-guide, developer-products, processreceipt, roblox-dev-intel]
status: researched
---

# Monetization Master Guide

Start any Roblox monetization work here. It covers, in order:

- the rules;
- what the market actually shows;
- how to design a catalog and present offers honestly;
- secure code for passes, developer products and paid random items;
- how to measure, and a check of Clean the Party.

Use it with:

- [[Monetization Patterns]]: pattern catalog, policy detail and platform numbers. This guide does not repeat them.
- [[Shop and Monetization UI]]: store layouts.
- [[Game Pass Market Analysis 2026-12]]: measured market data.

Evidence labels used throughout:

| Label | Meaning |
|---|---|
| **Official** | Roblox docs, usually through [[Monetization Patterns]] |
| **Observed** | Public data we measured |
| **Source** | A named creator or library |
| *Analysis* | Our reading of the evidence |
| *Hypothesis* | Not yet tested |

## 1. Order of work

1. **Retention first.** If players don't come back, fix the loop before adding offers (Official, Roblox staff advice in [[Monetization Patterns]]).
2. **Sell repeatable developer products first.** Build them into the core loop: currency, boosts, revives, hatches. Then add a small shelf of passes for permanent perks (*Analysis*, and the standing rule in the user's CLAUDE.md).
3. **Make receipt handling secure (§5) before any product goes live.**
4. **Log the shop funnel and economy events before launch (§6).** After launch, change one thing at a time and measure again.

## 2. Rules (Official)

- **Product types:**
  - Developer products can be bought again and again.
  - Passes are bought once.
  - Subscriptions renew monthly.
  - Private servers are a monthly rental.

  Creators receive 70% of the Robux spent. Details and links are in [[Monetization Patterns]].
- **Paid random items.** Disclose every outcome with exact odds summing to 100%, and explain enhancement effects in numbers. Where `PolicyService` reports paid random items as restricted, give a free or fixed-price path ([[Monetization Patterns]] § Gacha).
- **Prices.** Read prices at runtime with `MarketplaceService:GetProductInfoAsync`; never hard-code them.
  - `GetProductInfo` is now marked deprecated.
  - Price optimization and regional pricing mean players can see different prices (`11 LihFolk V2/11 Monetization Publishing and Live Ops/Game Passes.md`).
- **Only the server grants.** The client may prompt a purchase but never reports one. Grants come from:
  - `ProcessReceipt`, for products;
  - `PromptGamePassPurchaseFinished` plus `UserOwnsGamePassAsync`, for passes.
- **Protect young players.** The audience is young, so:
  - no pressure timers;
  - honest descriptions;
  - a free path to everything that matters;
  - no power sold in PvP ([[Monetization Patterns]] § Ethics).

## 3. What the market shows (Observed)

Figures from [[Game Pass Market Analysis 2026-12]]:

- **Passes are standard.** 80–88% of games sell passes, and the median game has 6–7 on sale at every size. Pass count and price don't track player count (rank correlation 0.05–0.06).
- **Common price points:** 99, 199, 299, 399 and 149 R$. 68–72% of prices end in 9.
- **Typical ladder** (games with 3+ passes):
  - cheapest pass about 50–67 R$;
  - middle pass 199 R$;
  - priciest pass 500–599 R$.

  Three in four games have an entry pass at 99 R$ or less. Three in ten have an anchor pass at 999 R$ or more.
- **Most common pass types:**

  | Type | Share of 1K+ CCU games | Median price |
  |---|---|---|
  | Multiplier | 56% | 199 R$ |
  | VIP | 49% | 299 R$ |
  | Starter or bundle | 28% | — |
  | Speed | 27% | — |
  | Cosmetic | 26% | — |
  | Storage or slots | 21% | — |
- **Big games retire passes.** [[Murder Mystery 2]] lists 73 passes but sells 3.
- **Not visible:** developer products, sales and revenue. Other games' revenue is never public, so treat any revenue figure as an estimate and label it.

## 4. Designing the catalog

| Slot | What | Price guide | Evidence |
|---|---|---|---|
| Entry pass | Cheap convenience: bigger bag, speed | 49–99 R$ | Observed: 3 in 4 games have one |
| Core passes (2–4) | Multiplier, auto, storage, VIP | 149–399 R$ | Observed medians: multiplier 199, auto 149, storage 159, VIP 299 |
| Anchor pass (optional) | The big permanent perk | 499–999 R$ | *Analysis*: only when the value is obvious |
| Currency packs (products) | 3–4 sizes, value per Robux rising with size | e.g. 29 / 129 / 249 / 499 R$ | *Analysis*. Show "+X% more" only if it is true |
| Timed boosts (products) | 2x coins or luck for 15–30 minutes | 49–99 R$ | *Analysis*. Show the stacking rules |
| Social product | Server-wide boost or party | about 99 R$ | *Analysis*: everyone benefits and the buyer is thanked by name |
| Starter pack (product, once) | Bundle for new players | 79–199 R$ | Official glossary item. Keep any discount window fair, such as a day rather than minutes |
| Paid random (product) | Spins, crates | — | Official: odds on every outcome and a `PolicyService` path |

Catalog rules:

- **Price for the genre.** Casual and obby games sit around 99 R$, action and RPG games around 299 R$ (Observed).
- **Show value in game terms.** For example: "2x coins for 15 min ≈ +N coins at your current rate", worked out from the player's own stats (*Analysis*).
- **Say how boosts stack and show the cap.**
- **Shop layout:** one hero item per page, with items grouped by purpose (Boosts, Currency, Perks). See [[Shop and Monetization UI]].
- **Keep the shelf tidy.** Retire passes rather than piling them up (Observed in big games).

## 5. Presenting offers without pressure

Presentation that helps players decide honestly. This draws on Roblox's contextual-purchase guidance (summarized in [[Monetization Patterns]]) and the shop rules in the user's CLAUDE.md:

| Do | Don't |
|---|---|
| Offer at the moment of need (bag full → bigger bag), with a cooldown after "no" | Shop pop-up on join; repeated prompts |
| Show the item working (in-world preview, showroom) | Images that overstate the effect |
| Show the free path next to the paid one | Hide or slow the free path |
| Make the close button as visible as Buy, with a plain "No thanks" | Guilt-trip refusal buttons ("No, I like being slow") |
| Use real deadlines only, shown once and never reset | Countdowns that restart |
| After a purchase, celebrate, then show where the item went | A silent grant the player has to hunt for |
| Put odds on the item itself (the wheel slice, the list row) | Odds behind a tiny "i" |
| Compute bundle savings from live prices | Invented "was" prices |

## 6. Secure implementation

### 6.1 Developer products: ProcessReceipt with ProfileStore

Rules:

- **One callback.** Exactly one server script sets `MarketplaceService.ProcessReceipt`, once.
- **Grant only after saving.** Return `PurchaseGranted` only after the save that contains the grant has reached the DataStore. Otherwise return `NotProcessedYet`; Roblox calls again later, including when the player rejoins.
- **Deduplicate by `PurchaseId`.** It is unique per purchase and stays the same across retries. Store it in the same save as the grant.
- **Block concurrent calls for the same purchase.** Never answer twice at once for the same `PurchaseId`. Without an in-flight guard, a second call can see the ID in memory and return `PurchaseGranted` while the first call's save is still pending. This was found by reading Clean the Party's `PlayerData.luau`, and how often it happens in live games is unknown. Clean the Party's guard was added on 2026-12-07 and *Tested* in Studio: an overlapping call answered `NotProcessedYet` at 0.0 s (see §8).
- **Unknown products.** An unknown `ProductId` returns `NotProcessedYet` with a warning, never `PurchaseGranted`.
- **Grant functions** change `profile.Data` only, do not yield, and must not be able to fail after their first change. A grant that fails halfway would be repeated on retry.
- **Analytics** are logged after the save is confirmed, outside the grant function.

The code below is adapted from ProfileStore's developer-product docs (`docs/devproducts/index.md` in the [ProfileStore repo](https://github.com/MadStudioRoblox/ProfileStore)), with an in-flight guard, a profile wait limit and analytics added. It is untested as written: test it with the checklist in §6.4 before use.

```lua
-- ServerScriptService/Purchases.server.luau: the only script that sets ProcessReceipt
local AnalyticsService = game:GetService("AnalyticsService")
local MarketplaceService = game:GetService("MarketplaceService")
local Players = game:GetService("Players")

local Profiles = require(script.Parent.Profiles) -- { [Player]: profile }, filled by your ProfileStore loader
local PURCHASE_ID_CACHE_SIZE = 100

-- grant(data) only changes data, never yields, and cannot fail after its first change
local Products = {
	[123456789] = { sku = "gems_s", currency = "Gems", amount = 120, grant = function(data)
		data.Gems += 120
	end },
}

local inFlight: { [string]: boolean } = {}

local function waitForProfile(player: Player, timeout: number)
	local deadline = os.clock() + timeout
	while Profiles[player] == nil and player.Parent == Players and os.clock() < deadline do
		task.wait(0.25)
	end
	return Profiles[player]
end

local function isSaved(profile, purchaseId: string): boolean
	local saved = profile.LastSavedData
	local cache = saved and saved.PurchaseIdCache
	return cache ~= nil and table.find(cache, purchaseId) ~= nil
end

-- Returns the decision and whether this call did the grant.
local function grantAndSave(profile, purchaseId: string, product)
	local cache = profile.Data.PurchaseIdCache
	if cache == nil then
		cache = {}
		profile.Data.PurchaseIdCache = cache
	end
	local grantedNow = false
	if table.find(cache, purchaseId) == nil then
		local ok, err = pcall(product.grant, profile.Data)
		if not ok then
			warn("[Purchases] grant failed", purchaseId, err)
			return Enum.ProductPurchaseDecision.NotProcessedYet, false
		end
		while #cache >= PURCHASE_ID_CACHE_SIZE do
			table.remove(cache, 1)
		end
		table.insert(cache, purchaseId)
		grantedNow = true
	end
	-- Wait until a save that contains this purchase ID has reached the DataStore.
	while profile:IsActive() do
		if isSaved(profile, purchaseId) then
			return Enum.ProductPurchaseDecision.PurchaseGranted, grantedNow
		end
		local before = profile.LastSavedData
		profile:Save()
		if profile.LastSavedData == before then
			profile.OnAfterSave:Wait()
		end
		if isSaved(profile, purchaseId) then
			return Enum.ProductPurchaseDecision.PurchaseGranted, grantedNow
		end
		task.wait(10)
	end
	-- Session ended: the ID is in Data, so the final save carries it and a retry will not grant twice.
	return Enum.ProductPurchaseDecision.NotProcessedYet, grantedNow
end

local function processReceipt(receipt)
	local product = Products[receipt.ProductId]
	if product == nil then
		warn("[Purchases] no handler for product", receipt.ProductId)
		return Enum.ProductPurchaseDecision.NotProcessedYet
	end
	local player = Players:GetPlayerByUserId(receipt.PlayerId)
	if player == nil then
		return Enum.ProductPurchaseDecision.NotProcessedYet -- retried when they join again
	end
	local purchaseId = receipt.PurchaseId
	if inFlight[purchaseId] then
		return Enum.ProductPurchaseDecision.NotProcessedYet -- the first call is still saving
	end
	inFlight[purchaseId] = true
	local decision, grantedNow = Enum.ProductPurchaseDecision.NotProcessedYet, false
	local profile = waitForProfile(player, 30)
	if profile ~= nil and profile:IsActive() then
		local ok, d, g = pcall(grantAndSave, profile, purchaseId, product)
		if ok then
			decision, grantedNow = d, g
		else
			warn("[Purchases] receipt error", purchaseId, d)
		end
	end
	inFlight[purchaseId] = nil
	if grantedNow and decision == Enum.ProductPurchaseDecision.PurchaseGranted and product.currency then
		pcall(function()
			AnalyticsService:LogEconomyEvent(player, Enum.AnalyticsEconomyFlowType.Source, product.currency,
				product.amount, profile.Data[product.currency], Enum.AnalyticsEconomyTransactionType.IAP.Name, product.sku)
		end)
	end
	return decision
end

MarketplaceService.ProcessReceipt = processReceipt
```

### 6.2 Game passes

```lua
-- Server: check ownership on join, grant live on purchase. Clients read the attribute; the server trusts only its own copy.
local MarketplaceService = game:GetService("MarketplaceService")
local Players = game:GetService("Players")

local PASSES = { AutoClean = 0 } -- name = pass ID

local function ownsPass(player: Player, passId: number): boolean?
	for attempt = 1, 3 do
		local ok, owns = pcall(MarketplaceService.UserOwnsGamePassAsync, MarketplaceService, player.UserId, passId)
		if ok then
			return owns
		end
		task.wait(attempt * 2)
	end
	return nil -- unknown: try again later (for example when the shop opens), never assume ownership
end

Players.PlayerAdded:Connect(function(player)
	for name, id in PASSES do
		if ownsPass(player, id) == true then
			player:SetAttribute("Pass_" .. name, true)
		end
	end
end)

MarketplaceService.PromptGamePassPurchaseFinished:Connect(function(player, passId, purchased)
	if not purchased then
		return
	end
	for name, id in PASSES do
		if id == passId then
			player:SetAttribute("Pass_" .. name, true) -- active now, no rejoin; the client celebrates and shows where it went
		end
	end
end)
```

### 6.3 Paid random items and prices

```lua
-- Server: fail closed. If the policy can't be read, treat paid random items as restricted.
local PolicyService = game:GetService("PolicyService")

local function paidRandomAllowed(player: Player): boolean
	local ok, policy = pcall(PolicyService.GetPolicyInfoForPlayerAsync, PolicyService, player)
	return ok and policy.ArePaidRandomItemsRestricted == false
end

-- Client: show the player's own price; hide a pass that is off sale.
local MarketplaceService = game:GetService("MarketplaceService")

local function priceText(id: number, infoType: Enum.InfoType): string?
	local ok, info = pcall(MarketplaceService.GetProductInfoAsync, MarketplaceService, id, infoType)
	if not ok or info == nil or info.PriceInRobux == nil then
		return nil
	end
	if infoType == Enum.InfoType.GamePass and info.IsForSale == false then
		return nil
	end
	return "R$ " .. info.PriceInRobux
end
```

### 6.4 Test before any product goes live

- [ ] Make a test purchase in Studio for every product and pass.
- [ ] The same `PurchaseId` processed twice gives exactly one grant (call the handler twice in a test).
- [ ] A concurrent call with the same `PurchaseId` returns `NotProcessedYet` while the first call is saving.
- [ ] An unknown `ProductId` returns `NotProcessedYet` and logs a warning.
- [ ] A player who leaves mid-purchase gets the grant on rejoin, once.
- [ ] With DataStore failing (Studio API access off), the result is `NotProcessedYet` and nothing is lost.
- [ ] A pass bought in game works without a rejoin.
- [ ] Prices come from `GetProductInfoAsync`; off-sale items are hidden.
- [ ] Odds show on every paid random item, and the restricted-policy path works.

## 7. Measure

- **Shop funnel.** Log the steps shop opened → item viewed → prompt shown → purchase finished, from the server, with one funnel session ID per shop visit: `AnalyticsService:LogFunnelStepEvent(player, "Shop", sessionId, step, stepName)` ([[YT - Tracking Funnel and Economy Events (Roblox Creators)]]).
- **Economy.** Log every Robux-bought currency grant as a Source event with transaction type `IAP`, after it is saved (§6.1).
- **What to watch:** conversion (payers ÷ daily players), ARPPU, and the funnel step where players drop off.
- **How to change things.** Change one price or offer at a time. Use Roblox's pricing tools and experiments where available ([[Monetization Patterns]] § Price anchoring). Per the analytics lessons in [[YT - How Top Studios Use Analytics and Experimentation (RDC 2025)]], check retention and session time alongside revenue.

## 8. Apply to Clean the Party

This compares Clean the Party's catalog (`src/shared/Config.luau`, read 2026-12-06) with the market data:

| Check | Clean the Party now | Market (Observed) | Verdict |
|---|---|---|---|
| Number of passes | 7 | Median 6–7 | Fits |
| Price endings | All end in 9 | 68–72% of prices | Fits |
| Entry pass ≤99 R$ | 2x Bag at 99 | 76% of games | Fits |
| Anchor pass ≥999 R$ | None (top is Infinite Storage at 499) | 30% of games | Optional, not needed (*Analysis*) |
| Multiplier pass | None. VIP gives +25% coins; 2x coins is only a 15-minute boost | 56% of 1K+ CCU games, median 199 | Gap worth testing, e.g. a permanent 2x Coins pass (*Hypothesis*) |
| VIP price | 399 | Median 299 | High end. Test 299 when traffic allows (*Hypothesis*) |
| Auto pass | Auto Clean at 299 | Auto median 149 | About twice the median, but it is the core pass. Measure before changing |
| Storage passes | 2x Bag 99 → Infinite Storage 499 | Storage median 159 | A clear entry-to-anchor pair |
| Developer products | Gems 29 / 129 / 249 / 499, boosts 49, server party 99, spins 49, starter pack 79 / 159 | Not visible | Built into the loop, matching the rule |
| Paid random items | 3 spins. Odds printed on every wheel slice (`UI.luau:1231`) and on each present odds row (`UI.luau:2414`) | Required by policy | Fits. `PolicyService` fails closed (`ShopService.luau:63`, `Runtime.luau:28`) |
| Starter offer | Half price for 24 hours, never re-armed | Fairness guidance | Fits |
| Price reads | `GetProductInfoAsync` since 2026-12-07 (`UI.luau` `price()`, `ShopShowroom.luau` `productPrice()`) | `GetProductInfoAsync` is current | Fits. *Tested*: the store shows live prices |
| Receipts | Since 2026-12-07: confirmed only from a stored save; each PurchaseId locked while it saves; no rollback; a saved mark runs after-purchase effects once | PurchaseId cache plus in-flight guard | Fits. *Tested* in Studio on the in-memory store; the real DataStore is pending (below) |

Live prices seen in Studio on 2026-12-07, on the owner's test account (*Observed*, cause unknown):

- gems 27 / 117 / 225 / 450;
- starter pack 72 / 144.

These are about 10% below the `Config.luau` comment prices in the table, so "all end in 9" may not hold for every player. Either the dashboard prices changed, or Roblox showed this account adjusted prices. Check the Creator Dashboard.

Receipt detail in `src/server/Services/PlayerData.luau` before the 2026-12-07 fix, from reading the code only (*Hypothesis*: not reproduced):

- **Concurrent duplicate.** `GrantReceipt` (line 278) answers `"already"` as soon as the ID is in memory (line 284), even while the first call's save (line 295) is still running. A concurrent duplicate call could return `PurchaseGranted` before the save succeeds. If that save then fails, the purchase is closed but not stored.
- **Rollback wipes coins.** On a failed save, the rollback (lines 299–304) restores a copy of the data taken before the save started. That would also erase any coins the player earned while the save was running.
- **Fix applied 2026-12-07** (project commit 294d171, project log CTP-091). Each step was *Tested* in Studio play through the real handler, on the in-memory store:
  1. The ID is locked while its save runs, and duplicates answer `"retry"`. *Tested*: an overlapping call answered `NotProcessedYet` at 0.0 s, and the gems were granted once.
  2. No rollback. The grant and the ID stay in the data, and only a stored save confirms the purchase (`savedIds`, the §6.1 pattern). *Tested*: during a forced save failure, coins earned in the meantime survived. Roblox's next call confirmed the purchase with no second grant.
  3. A saved `fresh` mark runs the effects that live outside the save (thank-you toast, analytics, Server Party) once, on the first call that finds the purchase stored. *Tested*: the Server Party started once, and a grant stored by the leave save was confirmed once in the next session.
- **Not tested:** the real DataStore (Studio API access is off), two servers, and Roblox's real retry timing.

The full list of improvements is in [[Clean the Party - Research-Backed Improvements]].

## References

- [ProfileStore (MadStudioRoblox)](https://github.com/MadStudioRoblox/ProfileStore): library repo. Its `docs/devproducts/index.md` holds the PurchaseId cache example (read from a local clone, 2026-12-06).
- [Sirrseals03/roblox-trend-tracker](https://github.com/Sirrseals03/roblox-trend-tracker): third-party dataset with the pass prices behind §3.
- Official Roblox monetization docs are linked from [[Monetization Patterns]] § References.
- LihFolk (read-only):
  - `11 LihFolk V2/11 Monetization Publishing and Live Ops/Developer Products and ProcessReceipt.md`
  - `11 LihFolk V2/11 Monetization Publishing and Live Ops/Game Passes.md`
  - `11 LihFolk V2/24 Worked Builds/Shop with Game Passes and Developer Products End to End.md`

Links: [[Roblox Development Intelligence - Master Index]] · [[Monetization Patterns]] · [[Shop and Monetization UI]] · [[Game Pass Market Analysis 2026-12]] · [[YT - Sell Developer Products with ProfileStore (Rileybytes)]] · [[00 Home]]
