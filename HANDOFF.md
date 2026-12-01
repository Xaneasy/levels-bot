# Handoff — levels-bot, 2026-12-01 (evening)

**Resume with:** `/dev-kit:project continue`. PLAN.md is the source of truth.

## Where we are
- Branch `feat/strategy-v2`, pushed. 233 tests green.
- M9 is done: the Market Maker Model is in `mmm.py` with a `[strategy]` config section.
- M10's grid is built and reviewed. It has 32 combos, in-sample pass columns, `[grid]` thresholds and a `meta.json` resume check. **It has not been run.**
- The trader answered STRATEGY.md §8 and added a new **key-level / 30m-close** setup (§8a-8b). Their priority is great entries.
- §8c: the ES/MES trading hours have NOT changed. Our cache is RTH-only. A real DOM, or the overnight session, means a new Databento spend.

## Next
Phase is **scope**. The user has more to add and will /clear first. Take in anything new they bring, then ask the open questions listed under **Blockers** in PLAN.md, in rounds of at most 4. Then re-plan the milestones and get the user's OK. Don't build before that.
