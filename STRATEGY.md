# levels-bot v2 strategy: Market Maker Model + key-level 30m close

Source: the trader's ICT notes ("Key Trading Points.md", chapters 01–17). This file turns them into rules
a program can follow. Every number here is a config default the grid or the trader can change.

Marks used below:
- **[doc]** the rule comes straight from the notes
- **[lead]** the notes leave it to judgment ("significant", "large"); this is a starting value. **The trader should check every [lead] item.**

Long setup = Market Maker Buy Model. Short = Market Maker Sell Model: the same rules mirrored (high ↔ low, above ↔ below).

---

## 1. Data and time frames

| What | From | Used for |
|---|---|---|
| 1m / 5m / 15m / 30m candles | built from the cached trades, clock-aligned in ET; each carries aggressive buy and sell volume | 15m: swings. 5m: sweep, displacement, FVG, OB. 30m: key-level close |
| 1H candles | cached ES.FUT 1H bars (all 24 hours) | consolidation range, key-level targets |
| 4H / daily / weekly / monthly | 1H resampled; the trading day starts 18:00 ET | targets, daily bias, key levels |

Instrument: **MES** (same prices as ES, $5 a point, $0.75 commission per side). **[lead]**

Trades are only cached for regular hours (9:30–16:00 ET), so entries happen only then. User 2026-12-01: stay RTH-only (no full-session or book data purchase).

**Order flow ("DOM")** [user 2026-12-01]: the trader's "DOM" is measured as the **aggressor ratio**: aggressive buy volume ÷ aggressive sell volume (or the inverse for shorts) over the candles in question, from the trades' aggressor side. Threshold is a grid option: **off** or the **top 10%** of real candles (measured 2026-12-01 on 40 in-sample days: 5m median 1.08, top 10% 1.23; 30m median 1.04, top 10% 1.10). The first guesses, 1.5 and 2.0, were reached by 0.8% / 0.1% of 5m and 0% of 30m candles, so they blocked every trade. A real resting book (MBP-10) is not used.

---

## 2. Building blocks

### 2.1 Swing high / swing low [doc]
- Swing high: a **15m** candle whose high is higher than the high of the **2** candles on each side. Swing low: the mirror. [trader 8a.1: swings on 15m]
- A swing is only known once the 2 candles after it have closed.

### 2.2 Break of structure and structure flip (MSS) [doc]
- Break of structure (BOS): a candle **closes** beyond the most recent swing in the direction of the trend. A wick doesn't count.
- Structure flip (MSS / change of character): the **first** close beyond the most recent swing *against* the current direction. For a long: the first 5m close above the most recent 15m swing high (the last lower high).
- An MSS only counts if a displacement made it (2.3). An MSS without displacement means no trade. [doc]

### 2.3 Displacement [doc]
All must hold, on 5m candles:
1. 3 or more candles in a row in the same direction (close > open for up). [trader 2026-12-01: "3 candles of 5 minutes as confirmation"]
2. Each candle's body is at least **70%** of its high–low range. [doc]
3. The run leaves at least one fair value gap (2.4). [doc] The gap's first candle (C1) may be the candle just before the run, as in the classic order block → displacement picture.

4. Order flow: the run's aggressor ratio in its direction is at least the grid threshold (off or 1.23, see §1). [trader 8a.1]

The old "average body ≥ 1.5× the previous 20 candles" rule is **dropped** (trader: too strict).

### 2.4 Fair value gap (FVG) [doc]
- Bullish: in three candles C1, C2, C3, the low of C3 is above the high of C1. Zone = C1 high to C3 low.
- Bearish: the high of C3 is below the low of C1. Zone = C3 high to C1 low.
- CE (consequent encroachment) = the 50% level of the zone.
- Minimum size: **2 ticks**. **[lead]** Smaller gaps are noise on 5m ES.
- Invalid once a candle **closes** beyond the far edge. For a bullish FVG, that's a close below C1's high. [doc]

### 2.5 Order block (OB) [doc]
- Bullish OB: the last down candle (close < open) before the displacement that made the MSS. Zone = that candle's low to high. CE = its 50% level.
- Bearish OB: the last up candle before a bearish displacement.
- Invalid once a candle closes beyond the far edge. For a bullish OB, that's a close below its low. [doc]

---

## 3. Daily bias: 5-point score [doc ch. 15]

Worked out once a day at **09:00 ET**, from the 1H bars, before the session opens. Each factor scores +1 (bullish), −1 (bearish) or 0.

| # | Factor | +1 | −1 | 0 |
|---|---|---|---|---|
| 1 | Weekly structure | last finished week made a higher high **and** a higher low than the week before | lower high and lower low | anything else |
| 2 | Weekly premium/discount | price below **45%** of last week's range (discount) | above **55%** (premium) | 45–55% (fair value) **[lead]** band |
| 3 | Daily order flow | the most recent daily swing broken on a close was a swing **high** (last 10 days) | a swing **low** | none broken in 10 days **[lead]** |
| 4 | Draw on liquidity | prior day's high is nearer to price than prior day's low | prior day's low is nearer | equal distance **[lead]**: "nearest pool" stands in for "most likely target" |
| 5 | Prior day's close | closed in the upper half of its range (above 55%) | lower half (below 45%) | 45–55% **[lead]** band |

Score = sum, from −5 to +5. [doc]

| Score | Action |
|---|---|
| +4 or +5 | longs only, full risk ($400) |
| +2 or +3 | longs only, half risk ($200) |
| −1 to +1 | no trades today |
| −2 or −3 | shorts only, half risk |
| −4 or −5 | shorts only, full risk |

Grid option: require |score| ≥ 4 (strong only) or ≥ 2 (strong and moderate).

---

## 4. The Market Maker setup (long; short is the mirror) [doc ch. 09]

### Phase 1: range (consolidation)
- The overnight range is **dropped** (trader 8a.4; user chose RTH-only).
- **Recent 1H consolidation:** high and low of the last **3** completed 1H bars, used only if that range is no wider than **1.5×** the average 1H bar range of the last 24 bars, so it is a real sideways range. **[lead]** Recomputed each hour.

### Phase 2: sweep of the range low
- During regular hours, price trades at least 1 tick **below** the range low. [doc]
- It's a sweep, not a breakdown, only if a 5m candle closes back **above** the range low, inside the same kill zone, and that reclaim candle's aggressor ratio (buy ÷ sell) is at least the grid threshold. [trader 8a.3: "depends on DOM"; numbers are lead's] Otherwise the setup is off for that side of the range today.
- Sweep low = the lowest price from the pierce until the MSS.

### Phase 3: structure flip with displacement
- After the sweep, a bullish displacement (2.3) closes above the most recent 15m swing high (only 15m candles already closed count). That is the MSS. [doc]
- Must happen within **60 minutes** of the sweep. **[lead]**

### Phase 4: entry on the retest
- Entry zone (grid option): the **FVG** left by the displacement (the first one, if several), or the **OB** before it. [doc]
- Place a **limit buy at the CE** (50%) of that zone once the MSS candle closes. [doc]
- The CE must sit in the **lower half** of the move from the sweep low to the displacement high (buy in discount). [doc] Otherwise skip.
- Fill rule: filled only when a trade prints **below** the limit price (traded through), because a touch may not reach the back of the queue.
- Cancel the order if: the kill zone ends; price reaches the target first; a 5m candle closes below the zone's far edge; or price trades below the sweep low.
- In the sim only the first two can fire: price must trade through the limit to reach the zone's far edge or the sweep low, which fills it first. A real resting limit behaves the same. [user 2026-12-01: accepted]

### Stop
- **2 ticks below the sweep low.** [doc] says "below the sweep low"; the 2-tick buffer is **[lead]**.

### Phase 5: target
Grid option, one of:
- **Other side of the range:** the range high. [doc T1]
- **Nearest 4H high, else previous session high:** the nearest high above the entry among the completed 4H bars of the current trading day (from 18:00 ET); if none is above the entry, the previous session's high; if that is not above the entry either, no trade. [trader 8a.5]

Reward-to-risk check: (target − entry) ÷ (entry − stop) must be at least **2.0**, or there is no trade. [doc]

### When
- The structure flip and the fill must both happen inside a kill zone. [doc ch. 07]
  - NY AM: **9:30–11:00 ET**
  - NY PM: **13:30–15:30 ET**
- Grid option: AM only, or AM and PM.
- Each side of a range can be traded once per day. **[lead]**

---

## 4b. Key-level 30m-close setup [trader 8b, user 2026-12-01: runs alongside MMM]

Priority from the trader: great entries.

### Levels
From the 1H bars, refreshed at each 30m close:
- **4H:** high and low of each completed 4H bar of the current and previous trading day.
- **Week / month:** previous week's and previous month's high, low and mid (50%).
- Grid option: 4H only · week/month only · all.

### Trigger
- **Hit:** a trade prints within 1 tick of a level. **[lead]**
- Within the next **2** 30m candles **[lead]**, a 30m candle closes:
  - at least 1 tick back on the near side → **respected** (reversal: long off a level hit from above, short off one hit from below), or
  - at least 1 tick beyond it → **disrespected** (continuation in the direction of travel).
- Order flow: that 30m candle's aggressor ratio in the trade's direction ≥ grid threshold.
- A close exactly on the level is neither; the next candle in the window decides. If none does, the hit expires and the level can be hit again. **[lead]**

### Entry, stop, target
- **Limit at the level** once the 30m candle closes (retest entry). [user 2026-12-01] Same trade-through fill rule as MMM. Cancel at kill-zone end or if price reaches the target first.
- **Stop:** 2 ticks beyond the trigger 30m candle's extreme. **[lead]**
- **Target:** the nearest 1H swing high (long) / low (short) beyond the entry, over the last 24 1H bars. [trader 8b reads "opposite side 1 hour high" / "ongoing side 1 hour low"; lead reads both as the next 1H swing in the trade's direction]
- Reward-to-risk ≥ 2.0, else no trade. Kill zones, sizing, daily limits and account: as MMM (§5).
- Each level can trigger once per day.

### Options (M13/M14, grid dimensions; defaults reproduce the rules above)
- **Levels `d4h`:** the prior trading day's high/low (18:00-18:00 ET, from 1H bars closed by now) plus the 4H levels. [M14]
- **Side `respected` / `disrespected`:** trade only bounces or only breaks; the other kind is skipped (`side`). [M14]
- **Target `level`:** 2 ticks before the nearest key level in the trade's direction that is >= 4 ticks beyond the entry; none = skip `no_target`; no R:R check. [M14]
- **Trend `with_open`:** only trade a side that agrees with the day's first RTH print (long above it, short below). [user 2026-12-01]
- **Stop `8` / `16`:** fixed 8 or 16 points from the entry instead of the candle extreme. [user 2026-12-01]
- **Target `1R` / `2R`:** 1 or 2 times the stop distance instead of the swing (no min R:R check). Measured from the limit; with the candle stop, the distance is limit to candle stop. [user 2026-12-01]

---

## 5. Risk and account

| Rule | Value |
|---|---|
| Starting balance | $3,000 |
| Risk per trade | $400 full, $200 half (from the bias score) |
| Sizing | contracts = risk ÷ ((stop distance in points + 2 ticks of slippage) × $5 + $1.50 commission), rounded down; skip if 0 |
| Max loss per day | $800 **[lead]** (two full losses) |
| Max trades per day | 2 **[lead]** |
| Blow-up | once the balance is below $400, trading stops for good and the run is reported as blown, with the date |
| Flatten | 15:55 ET; nothing is held overnight |
| Costs | 1 tick slippage on market fills (stops, flatten); limit fills at the limit price |

---

## 6. Grids

### MMM (32 combos)
| Setting | Options |
|---|---|
| Order flow threshold | off · 1.23 (5m top 10%) |
| Target | other side of range · nearest 4H / previous session high/low |
| Entry zone | FVG CE · OB CE |
| Bias strictness | \|score\| ≥ 4 · \|score\| ≥ 2 |
| Kill zones | AM only · AM + PM |

### Key-level (24 combos)
| Setting | Options |
|---|---|
| Level set | 4H · week/month · all |
| Order flow threshold | off · 1.10 (30m top 10%) |
| Bias filter | off · \|score\| ≥ 2 |
| Kill zones | AM only · AM + PM |

## 7. Pass rules (fixed before the grid runs; confirmed by user 2026-12-01)
Judged on in-sample data (2026-05-27 → 09-26) only:
1. The account never blows up.
2. Expectancy > $0 per trade after costs.
3. Profit factor ≥ 1.3.
4. Fewer than 30 trades: flagged as a small sample.

Combos that pass are checked once on 2026-09-27 → 11-27. The final yes/no uses December 2026 data.

---

## 8. Questions for the trader (answered 2026-12-01, see 8a; still to check: every [lead] item, especially §4b)
1. Swing = 2 candles each side on 5m. Is that what "significant" means to you, or do you read swings on 15m?
2. Displacement bodies 1.5× the recent average: too strict or too loose?
3. Sweep must close back inside within 15 minutes: does that match what you see?
4. Overnight range: does Asia + London (18:00–09:00) match the range you mark, or do you use a different window?
5. "Recent 4H high/low" as the target: the nearest one within the last day? Or the last 4H swing point?
6. Is there anything you check before entering that isn't in this file (volume, the DOM, news, day of week)?
7. Displacement compares candle bodies with the previous 20 candles, but our trade data starts at 9:30, so 20 five-minute candles don't exist until about 11:10. Until then the bot compares with however many candles there are since 9:30. Is that OK, or should the opening range count differently?

### 8a. Trader's answers (2026-12-01, verbatim; lead's reading in brackets, to confirm next session)
1. "Read swings on the 15 minute after confirmation of order block using (DOM) as a scale to find displacement in buy to sell ratio."
   [Swings move from 5m to 15m and count only after an OB is confirmed. Displacement is judged by the buy:sell ratio of aggressive volume. Our trades data has the aggressor side, so this ratio can be computed without new data. A real DOM (resting orders) can't.]
2. "Too strict, set displacement bodies to 5." [Unclear: 5 what? Five candles in the run, a body 5× the average, or 5 points? Ask.]
3. "Depends on order (DOM)." [Sweep reclaim is decided by order flow, not a fixed 15 minutes. That needs a rule with numbers.]
4. "Overnight windows will not matter due to new intra-week futures trading laws." [See 8c: the ES schedule hasn't changed. Ask what the range should be instead.]
5. "Target the nearest 4h high/low if within current day session or target previous session high low."
6. "For now focus strictly on volume and DOM data."
7. "Update yourself on the new futures laws which allow for 24 hour trading during business days/week." [See 8c.]

### 8b. Trader's overall notes (2026-12-01, verbatim)
"Using the DOM, 4hr high/lows, previous month and week high/low/mid allows sight of stronger price points which are used as reversal or continuation levels by institutional sponsorship. Analyze price hitting any of these key levels and wait for a 30 minute candle close above or below level of interest. Enter trade and target the opposite side 1 hour high if level is respected or ongoing side 1 hour low if price level is disrespected. Position size interchangeable."
Priority from the trader: **focus on getting great entries.**

[Lead's reading: this is a key-level setup, separate from the Market Maker Model.
- Levels: 4H high/low, plus the previous week's and previous month's high, low and mid. These come from the 1H bars we already have.
- Trigger: price reaches a level, and a 30m candle closes beyond it ("disrespected", a continuation) or back on the near side ("respected", a reversal).
- Target: the 1H high on the opposite side (respected), or the 1H low in the direction of travel (disrespected).
- Not stated: the stop, the entry type (market at the close or a limit), and which 1H high/low counts.]

### 8c. Trading hours, checked 2026-12-01
ES/MES trade Sunday 18:00 to Friday 17:00 ET, with a daily halt from 17:00 to 18:00. That isn't new.
- The 2026 change is 24/7 trading for CME crypto futures (from 2026-05-29).
- A CFTC request for comment on 24/7 trading for other futures (2026-06-22) has no decision yet.
- Our cache holds RTH trades only (09:30–16:00). Trading or measuring the overnight session needs full-session trades data, which is a new Databento cost (check `metadata.get_cost` first).
- True DOM (the resting book) needs MBP-10 or MBO data, which is also a new cost.

---

## 9. Barebone models (locked 2026-12-01)
Five fixed models, rules locked before the run; no changes after seeing results. `levels-bot grid --strategy barebone` runs exactly these.
- Common: MES, $3,000 account, $400 risk per trade, kill zones 9:30-11:00 + 13:30-15:30 ET, max 2 trades/day, $800 daily loss cap, flat 15:55. Levels = prior trading day high/low + 4H highs/lows (current + previous trading day). Stop = 8 pts from entry (sweep: 2 ticks beyond the sweep extreme). Target = 2 ticks before the next key level in the trade's direction that is >= 4 ticks beyond the entry; no level = no trade. No flip, no flow ratio, no bias score, no R:R filter.
1. **Bounce:** price hits a level, a 30m candle closes >= 1 tick back on the near side within 2 candles, limit at the level.
2. **Break:** price hits a level, a 30m candle closes >= 1 tick through it within 2 candles, limit at the level (retest).
3. **Bounce + trend:** model 1, only if the trade side agrees with price vs the day's RTH open.
4. **Break + trend:** model 2, same trend rule.
5. **Sweep:** price trades >= 1 tick beyond the prior day's high (low), then a 5m candle closes back inside: enter short (long) at market on the next print; stop 2 ticks beyond the sweep extreme (most extreme print between the pierce and the reclaim close); once per side per day; the entry must be inside a kill zone.

---

## 10. Confidence model (locked 2026-12-01, draft weights by the lead; the trader may replace them only before a run, never after)

One neuron scores every 5m close inside a kill zone, for long and for short. It fires only when the confidence clears `p_min`; the same number then sets the stop range, the take-profit and the size. Nothing here is fitted to past trades.

### Factor strengths sᵢ ∈ [−1, +1] for side d (+1 long, −1 short)
| # | Factor | Strength | "alone %" range (pessimistic used) |
|---|---|---|---|
| 1 | Daily bias | day_bias score (−5..+5) × d ÷ 5 | 62–70% |
| 2 | Liquidity sweep | a key level (d4h set) on the far side was pierced ≥1 tick in the last 60 min and price is back across it: min(1, sweep depth ticks ÷ 8); else 0 | 58–65% |
| 3 | Structure flip | last 60 min: a 5m close broke the latest 15m swing in direction d with displacement (§2.3, flow not required) = +1, without displacement = +0.5; latest break against d = −1; none = 0 | 58–65% |
| 4 | PD array entry | price within 2 ticks of the CE of the FVG (else OB) left by that displacement = 1; inside the zone = 0.5; else 0 | 53–58% |
| 5 | Premium / discount | pos = (price − range low) ÷ (range high − range low), range = trading day so far (from 18:00 ET, 1H bars + RTH prints); s = d × (1 − 2·pos) | 53–58% |
| 6 | Order flow | aggressor ratio r of the last 3 5m candles for side d; s = clamp((r − 1) ÷ 0.23, −1, 1) if r ≥ 1 else −clamp((1/r − 1) ÷ 0.23, 0, 1) (1.23 = top 10% of real 5m candles) | 53–60% |
| 7 | Room to target | b₁ = distance to the first key level ≥ 4 ticks beyond entry ÷ S; s = clamp((b₁ − 1) ÷ 2, −1, 1); no level = −1 | 52–55% |
Kill zone is a gate, not a factor (§4 "When").

### Equations
```
wᵢ = ln(aᵢ / (1 − aᵢ))            aᵢ = pessimistic "alone %" above
z  = w₀ + Σ wᵢ·sᵢ                 w₀ = −0.6 (all factors half-strength ≈ 55%)
p  = 1 / (1 + e^−z)               chance of +1R before the stop
S  = max(structure stop, 0.5 × ATR(15m, 14))    structure stop = 2 ticks beyond the sweep extreme, else beyond the latest 15m swing against d
P(b) = (1 − e^−z) / (1 − e^−z(1+b))             chance of +bR before −1R (b = 1 gives p)
for the first two key levels beyond entry (≥ 4 ticks): bⱼ = (distance − 2 ticks) ÷ S
c   = cost in R = ($1.50 + 1 tick) ÷ (S × $5 per point)
EVⱼ = P(bⱼ)·bⱼ − (1 − P(bⱼ)) − c
G(f, b) = P·ln(1 + f·b) + (1 − P)·ln(1 − f)
fire if p ≥ p_min and max EVⱼ > 0; take-profit = the level with the highest G
f = min(f_cap, λ · (P·b − (1 − P) − c) ÷ b)     risk = f × account balance
contracts = floor(risk ÷ (S × $5 + 2 ticks slippage + $1.50))   same per-contract cost as the engine uses for every model; 0 contracts → skip
```
Settings: p_min = 0.58, λ = 0.5, f_cap = 0.10. Entry at market on the print after the 5m close. One position at a time; after an exit, no new entry on the same side for 30 min. Daily loss cap and max trades/day as §5. Every kill-zone evaluation is journalled (strengths, z, p) so calibration can be checked: do 65% calls win more than 58% calls?

---

## 11. Structure flip model (locked 2026-12-02, before any test data was bought)

Lead from M15 (exploratory, seen data 2026-05-27 → 11-27): when a 5m close had broken the latest 15m swing in the trade's direction, price reached +1S before −1S 61% of the time (n = 511 overlapping evaluations) vs ~50% overall. This model trades that single fact, with a symmetric 1:1 bet of the same size every time.

| Rule | Value |
|---|---|
| Instrument / account | MES, $3,000 start |
| Swings | 15m candles from the day's RTH trades; swing high/low = 2 candles each side (§2.1); only confirmed swings (all 5 candles closed) count |
| Trigger (long) | the first 5m close above the most recent confirmed 15m swing high; each swing triggers at most once. Short = mirror |
| When | the trigger candle's END time is inside a kill zone (9:30–11:00, 13:30–15:30 ET, start inclusive, end exclusive): the 13:25–13:30 candle counts, the 10:55–11:00 and 15:25–15:30 candles don't (same convention as §10) |
| Entry | market, on the print after the trigger close |
| Stop | S = max(distance to 2 ticks beyond the most recent confirmed 15m swing on the other side, 0.5 × ATR(15m, 14)) |
| Target | 1R (entry ± S) |
| Size | fixed $150 risk per trade (5% of the $3,000 start, the same every trade); contracts = floor(150 ÷ (S × $5 + 2 ticks slippage + $1.50)); 0 → skip |
| Limits | one position at a time; max 2 trades/day; $800 daily loss cap; flat 15:55; blown when the balance is below $150 |
| Costs | as §5 (1 tick slippage on market fills, $0.75/side) |

Break-even win rate at 1:1 after costs ≈ 54–55% (costs ≈ 8–10% of R on an 8-pt stop).

### Test protocol (locked)
1. Sanity run on 2026-05-27 → 11-27 (seen data; only checks the code reproduces roughly the 61% lead; not evidence).
2. ONE run on data bought after this lock and never looked at (2025-06 → 2026-05). Pass = §7 rules (never blown, expectancy > 0 after costs, profit factor ≥ 1.3, ≥ 30 trades) AND win rate ≥ 55%. No changes after seeing it.
3. If it passes: paper-forward on December 2026+ data.

### 11b. Structure flip v2: overnight and prior-day context (locked 2026-12-02, before the unseen run)
Identical to §11 except where the 15m candles come from:
- "Previous trading day" = the most recent earlier day with ES 1-minute bars between 09:30 and 16:00 ET (so holidays are skipped and half-day sessions count) [lead 2026-12-02, decided before the unseen run].
- Before 09:30 ET each day, the 15m series is seeded with 15m candles built from ES 1-minute bars (ohlcv-1m, ES.v.0) covering the previous trading day's 09:30 → today's 09:30 ET (prior RTH + overnight Globex). Only 1-minute bars that have fully closed before 09:30 are used; the 17:00–18:00 halt is simply a gap.
- From 09:30 the series continues with 15m candles built from RTH trades, as in v1.
- Swings (confirmed only) and ATR(15m, 14) use the combined series, so both exist at the open.
- A swing whose first 5m close beyond it happened before 09:30 is already spent (5m closes before 09:30 are judged from the 1-minute bars only to mark swings spent, never to trade).
- Everything else (trigger, kill zones, stop, 1R target, $150 size, limits) is §11.
Test protocol: v1 and v2 each run ONCE on the unseen 2025-11-24 → 2026-05-26 data; pass rules as §11.

---

## 12. v3: top-down confidence on the structure flip (locked 2026-12-02, signed off by user)

Purpose (user 2026-12-02): rules only, nothing fitted. Read the big picture first (weekly/daily bias, pre-market move, overnight consolidation), then the 15m/5m price action, then the Key Trading Points methods; trade only when they agree. 5 small variations of one base show which direction to focus on. Run on the year we own (seen data: exploratory, ranks directions); the winning direction is confirmed later on fresh data.

### Trigger (from §11b)
A 5m close beyond the most recent confirmed 15m swing (15m series seeded from overnight + prior-day 1m bars), trigger candle end time inside a kill zone. Side d = +1 long, −1 short. The trigger alone never trades; it opens a confidence check.

### Confidence C ∈ [−1, +1]
Each factor scores s ∈ [−1, +1] for side d. C = w_H·mean(H) + w_L·mean(L) + w_K·mean(K). Base weights w_H 0.40, w_L 0.35, w_K 0.25.

| Layer | Factor | Strength |
|---|---|---|
| H: big picture | h1 Daily bias | §3 score × d ÷ 5 |
| | h2 Pre-market move | clamp(d × (09:30 price − prior RTH close) ÷ (0.5 × prior RTH range), −1, 1) |
| | h3 Overnight range | overnight = 18:00→09:30 ET. Price beyond the overnight high (long) = +1 if the overnight range was coiled (≤ 50% of prior RTH range), else +0.5; beyond the opposite side = −1; inside = d × (2·pos − 1) × 0.5 |
| L: price action | l1 Flip quality | trigger with displacement (§2.3, flow not required) = +1, without = +0.5 |
| | l2 Sweep | §10 factor 2 (key level on the far side pierced and reclaimed in the last 60 min) |
| | l3 Order flow | §10 factor 6 (aggressor ratio of the last 3 5m candles) |
| K: Key Trading methods | k1 Key level | trigger candle closed through a key level (4H, prior day H/L) in direction d = +1; else 0 |
| | k2 Premium/discount | §10 factor 5 |
| | k3 Room to target | §10 factor 7 |

Trade when C ≥ c_min. (Why a weighted score and not §10's logistic: §10's p topped out at 0.59 and fired once in six months; a weighted score is easy to read and to set by hand.)

### Stop, target, management
- Stop: §11 S = max(2 ticks beyond the latest confirmed 15m swing on the other side, 0.5 × ATR(15m, 14)).
- Target set by confidence: C ≥ 0.50 → the second key level beyond entry that is ≥ 1R away; otherwise the first such level; none → 2R. [lead, before any run: C ≥ 0.50 with only one level ≥ 1R away takes that level; equal prices count as one level; a level's exact price, no tick offset]
- At +1R the stop moves to breakeven; after that it trails to 2 ticks beyond each newly confirmed 15m swing in the trade's direction (only ever tightens).
- Size fixed $150 risk (as §11) so variants compare like for like. Limits, costs, kill zones, flat 15:55, blow-up as §11.

### The 5 variants (only these change)
| Model | Change from base |
|---|---|
| v3_base | c_min 0.30, market entry on the print after the trigger |
| v3_strict | c_min 0.50 |
| v3_htf | base + bias must agree (score × d ≥ 2) and h2 ≥ 0 |
| v3_retest | base gate; limit entry at the FVG CE left by the displacement, else 50% of the trigger candle; cancelled after 30 min or if price reaches the target first |
| v3_premarket | weights H 0.60, L 0.25, K 0.15 |

### Reading the results (user 2026-12-02)
Never blown, expectancy > 0 after costs, PF ≥ 1.3. No win-rate rule (user: a 20% win rate is fine if the wins are big enough). No minimum trade count; under 15 trades is flagged "too few to trust yet". Every trigger is journalled with all 9 strengths and C, fired or not.

---

## 13. v3 weight sweep (locked 2026-12-02, user; written before any sweep run)

Purpose (user): same 9 factors, same formula, same rules as §12 v3_base; only the factor weights change, so confidence (and with it the gate and the C-driven target) changes. See which weightings work in general, not on one stretch of days.

### Formula (unchanged in shape)
9 factor weights wᵢ ≥ 0, normalised so Σwᵢ = 1. C = Σ wᵢ·sᵢ. §12's base is the special case wᵢ = w_layer ÷ 3 (H 0.40, L 0.35, K 0.25). Everything else is v3_base: c_min 0.30, market entry, no htf gate, target C ≥ 0.50 → second key level (else first, none → 2R), BE at +1R then 15m trail, $150 risk, §11 limits. The stop is structural (§11) and does not depend on C.

### The 150 weight sets (generated by code with a fixed seed, before any run)
| Group | Count | Weights |
|---|---|---|
| base | 1 | §12 |
| factor heavy | 9 | factor i gets 3× its base share, then renormalise |
| factor dropped | 9 | factor i = 0, then renormalise |
| layer heavy | 3 | one layer 0.60, the other two 0.20 (split equally inside each layer) |
| layer dropped | 3 | one layer 0, the other two 0.50 |
| random | 125 | Dirichlet(α = 1) over the 9 factors, seed 13 |

### Test protocol
1. Train = the first 60% of trading days in 2025-11-24 → 2026-11-27 (chronological); held-out = the last 40%.
2. Run all 150 on train. Rank by net $ on train.
3. Top 10% (15, `--top`) run on held-out and on all months. Report train, held-out and all separately, with §12 pass rules (never blown, expectancy > 0, PF ≥ 1.3; < 15 trades flagged).
4. Read the held-out column: with 150 tries some will look good on train by luck alone. A weighting is only interesting if it also holds on held-out.

### 13b. Model types and trade context (locked 2026-12-02, user, before any sweep run)
- Each of the 150 weight sets runs under 5 model types = 750 runs:
  1. `mkt`: market entry (§13 as above)
  2. `rt`: retest limit entry (§12 v3_retest rules)
  3. `mkt_htf`: market + §12 htf gate
  4. `rt_htf`: retest + htf gate
  5. `mkt_c40`: market, c_min 0.40
- Train ranking: all 750 by train net; top 10% (75) go to held-out + all months.
- Report adds, per weight set: how many of its 5 types passed on held-out (robust across types = the signal).
- For each finalist's all-months run, every trade is saved with its context: 1m candles (OHLCV + aggressive buy/sell volume) from 60 min before entry to 30 min after exit, the 9 strengths, C, target choice, key levels (4H, prior-day H/L, overnight range, the 15m swings behind the stop), every stop move, and the exit reason.

---

## 14. v4: three models from the weight sweep's training data (locked 2026-12-02, user asked for 1-3 strong models)

Built ONLY from out/sweep/train.csv (the first 60%: 2025-11-25 → 2026-07-06). The sweep's final stage was stopped by the user; the 7 held-out rows it wrote were not opened. Everything is §12 v3 with retest entry (the best type: 34 of the top 75), no htf gate, $150 risk; only weights and c_min differ.

Training-data evidence (750 runs): weight on h3 overnight range correlates +0.39 with net (positive in all 5 types), l3 order flow +0.18 (all 5), k1 key level +0.11, l2 sweep +0.10; h1 bias −0.21, k2 premium/discount −0.25, k3 room −0.31 (negative in nearly every type); l1 ≈ 0.

| Model | Weights (h1 h2 h3 l1 l2 l3 k1 k2 k3) | c_min | Idea |
|---|---|---|---|
| v4_robust | mean of the 6 weight sets that passed in ≥ 4 of 5 types (rand_091/099/009/034/000/118): .080 .098 .305 .037 .094 .172 .072 .061 .081 | 0.30 | weights that worked whatever the entry style |
| v4_blend | mean of the top 75 train runs: .075 .077 .180 .103 .135 .137 .164 .080 .049 | 0.30 | the contenders' average |
| v4_focus | only the factors that helped: h3 .40, l3 .25, k1 .20, l2 .15, rest 0 | 0.60 | few, clear trades |

Train-window amendment (before any held-out run): v4_focus at 0.40 took 71 trades (not selective); thresholds tried on TRAIN only: 0.50 → 56 tr PF 1.56, 0.55 → 40 tr PF 1.70, 0.60 → 29 tr PF 2.23; locked 0.60.
Train results: v4_robust 34 tr +$642 PF 1.55; v4_blend 60 tr +$1,296 PF 1.64; v4_focus (0.60) 29 tr +$1,153 PF 2.23.
Protocol: one sanity run on the train window; then ONE run each on held-out (2026-07-06 warm-up, 07-07 → 11-25). No changes after. Pass = §12 (never blown, expectancy > 0, PF ≥ 1.3; < 15 trades flagged).

Held-out result (one run each, 2026-07-07 → 11-25, no changes after): v4_blend PASS 44 tr +$851 45% win PF 1.52 (+$511 without its biggest win); v4_robust FAIL 24 tr +$101 PF 1.10; v4_focus FAIL 18 tr −$353 PF 0.59. The most tuned model (focus) failed hardest; the plain average of the top 75 held up.

---

## 15. Confidence exit ladder for the 3 v4 models (user 2026-12-02; entries unchanged)

User: entries are fine; exits should be driven by the confidence at entry and lean on key levels; take part of the profit on the way, move the stop to entry so the rest is "guaranteed", trail the rest. Ratios are explored, not fixed. Entries, weights, c_min, sizing ($150 risk) stay exactly §14.

### Confidence scale
C_rel = clamp((C − c_min) ÷ (1 − c_min), 0, 1): 0 = just cleared the gate, 1 = maximum confidence.

### Take-profit (level-based)
Key levels = 4H highs/lows, prior-day high/low, overnight high/low (dedup, exact price). Candidates = levels beyond entry at least `tp_min_r` × S away, nearest first. `tp_r_hi` (default 0 = off, added 2026-12-03 after exit round 5): the minimum becomes `tp_min_r` + (`tp_r_hi` − `tp_min_r`) × C_rel, and the no-level fallback shifts by the same amount, so confidence sets how far the target must be. `tp_front` (ticks, default 0, added 2026-12-02 after exit round 1) places a level TP that far before the level; candidates are still chosen on the level price, so a fronted TP may sit slightly inside `tp_min_r` × S (never at or through entry).
- `tp_mode = "c50"`: §12 rule (C ≥ 0.50 → 2nd candidate, else 1st; none → 2R).
- `tp_mode = "tiers"`: C_rel < 1/3 → 1st, < 2/3 → 2nd, else 3rd (or the farthest that exists); none → `tp_fallback_r` × S.

### Partial (the "half profit + stop to entry" step)
- Trigger: price reaches entry + f × (TP − entry), f = f_lo + (f_hi − f_lo) × C_rel (higher confidence → wait longer).
- Size: p = p_hi − (p_hi − p_lo) × C_rel of the contracts (higher confidence → keep more on). Contracts closed = round(p × qty), at least 1 and leaving at least 1; with qty 1 no contracts close (see lock).
- Then the stop moves to entry + `lock` × (trigger price − entry) (lock 0 = breakeven; lock in (−1, 0) only cuts risk, added 2026-12-02 after exit round 1). With qty 1 this lock is the whole partial step.
- `fractional = true` (research only, labelled in every output): P&L is computed as if the position could be split exactly (p of the size closes at the trigger), to show the ladder's shape for an account large enough for ≥ 2 contracts. Never used for pass/fail.

### Trail (after the partial)
- `none`: remainder rides to TP or the locked stop.
- `late_trail` (default "off", added 2026-12-03 after the trade study: flattened trades gave back ~0.5R): from that ET time the stop also trails 2 ticks beyond each 5m swing confirmed after it, with or without a partial; the tighter of this and the trail above wins. Switch-on is the first print at or after that time with the position open, so for a retest filled later, swings confirmed before the fill count as old.
- `level`: each time price trades `trail_buf` ticks beyond a key level in the trade's direction, the stop moves to that level − `trail_buf` ticks (only tightens).
- `swing15` / `swing5`: 2 ticks beyond each newly confirmed 15m / 5m swing (only tightens).
- Before the partial the stop stays at S (no BE at +1R; the ladder replaces §12's BE rule). Flat 15:55 as always.

### Testing (lead runs unattended while the user is away)
Develop on the train window (2025-11-25 → 2026-07-06). Promising settings are checked on the last ~5 months (2026-07-06 warm-up → 11-25), which v4 has already seen once, so held-out here is a second look, not proof. The only clean test left is Dec 2026+.

### 15b. Results (rounds 1-8, 2026-12-02/03; train = first 60%, held-out = last 101 days, a second look only)
Grids `grids/exits_r1..r8.toml`, results `out/exits/r*/results.csv`, log in PLAN.md M21.
- **Best shared exit: `tp3.0_f95`**: `tp_mode` c50, `tp_min_r` 3, `tp_fallback_r` 4, partial f .95, p .5, lock 0, trail swing15.
  - Train: blend +$1998 (PF 1.76), robust +$1158 (PF 1.88), focus +$2128 (PF 3.24). Total +$5284 vs +$3090 for the §12 exits.
  - Held-out: blend +$1408 (PF 1.80), robust +$731 (PF 1.73), focus +$62 (PF 1.07). Total +$2201 vs +$599.
  - All 251 days: +$7485 vs +$3689. It beats the §12 exits in most months, with the same or fewer losing months.
- **What it means:** a fixed stop, a target at a key level at least 3R away (else 4R), and the 15:55 flatten. Few trades reach 95% of the target, so the partial, trail, tiers and level trail seldom act. The trades flattened at 15:55 carry most of the profit.
- **What failed:**
  - Early partials or locks (25-50% of the way to TP) choke runners.
  - The level trail and a 2R fallback both did worse.
  - Above 3.25R or a 4.5R fallback, results drop off a cliff.
  - The late-day 5m trail (`late_trail` 14:30) improved train (+$5938) but lost on held-out (+$2003 vs +$2201), so it was not adopted.
- **Confidence and exits:** above the gate, C does not predict how far a trade runs. Correlation of C with MFE in R: blend 0.01, robust 0.17, focus −0.05. Scaling the minimum target with C (`tp_r_hi` 2→4) and the inverse (3→2) both tie a fixed 3R. C works as an entry filter, not as a sizing signal for TP/SL.
- **Slippage stress** (all days, v5 models): with 3 ticks instead of 1 the total is +$6798 vs +$7485, PF 1.74-2.21, and every model still passes.
- **Flatten time** (engine `flatten`, which also stops new entries; v5 models): a smooth curve peaking at 15:15 on both windows. Train: 14:30 +$5143, 15:00 +$5648, 15:15 +$5867, 15:30 +$5414, 15:55 +$5284. Held-out: 15:00 +$2742, 15:15 +$3400 (all 3 pass, focus PF 1.67), 15:55 +$2201. Drawdowns are lower too. Recommended: flatten 15:15; this is a §5 account rule, so the user decides. Over all 251 days: +$9266 vs +$7485, better in 8-9 of 13 months per model. The gain comes from closing open trades before the last 40 minutes. Entries after 15:15 net to about $0.
- **Wider risk** ($200/$300 per trade, train only): PF falls on all 3 models, and at $300 the drawdown reaches $1859 on a $3k account. Not adopted; the user decides risk size.
