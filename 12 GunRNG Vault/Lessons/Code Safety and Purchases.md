# Code Safety and Purchases
Official Roblox docs, read 2026-12-01. Sources: [[Study Sources]]

## Never trust the player's device
- Check every value, range, distance, rate, ammo and cost on the server
- Ask of each remote: what if it sends anything, 1,000 times a second?

## Saving
- UpdateAsync with a session lock; autosave with a random offset (the sample uses 180s)
- If loading fails, play on defaults but never save over the real data, and block purchases
- Save everyone in parallel on shutdown; about 30 seconds

## Purchases
- ProcessReceipt in one server script. Save the PurchaseId and the item, then return PurchaseGranted; otherwise NotProcessedYet
- Never grant from PromptProductPurchaseFinished
- Passes: check with pcall, do not save pass benefits into data, confirm with GetPassOwnershipAsync. Pass free trials can be enabled from 2026-12-02

## Tracking (published game only)
- LogOnboardingFunnelStepEvent, LogFunnelStepEvent, LogEconomyEvent
