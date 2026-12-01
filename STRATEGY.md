# levels-bot v2 strategy: intraday Market Maker Model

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
| 1m / 5m / 15m candles | built from the cached trades, clock-aligned in ET | 5m: sweep, structure flip, displacement, FVG, OB. 1m: entry fills |
| 1H candles | cached ES.FUT 1H bars (all 24 hours) | overnight range, consolidation range |
| 4H / daily / weekly | 1H resampled; the trading day starts 18:00 ET | targets, daily bias |

Instrument: **MES** (same prices as ES, $5 a point, $0.75 commission per side). **[lead]**

Trades are only cached for regular hours (9:30–16:00 ET), so entries happen only then.

---

## 2. Building blocks

### 2.1 Swing high / swing low [doc]
- Swing high: a candle whose high is higher than the high of the **2** candles on each side. Swing low: the mirror. **[lead]** The doc says "both sides" and "significant swings only", so 2 each side, not 1.
- A swing is only known once the 2 candles after it have closed.

### 2.2 Break of structure and structure flip (MSS) [doc]
- Break of structure (BOS): a candle **closes** beyond the most recent swing in the direction of the trend. A wick doesn't count.
- Structure flip (MSS / change of character): the **first** close beyond the most recent swing *against* the current direction. For a long: the first 5m close above the most recent 5m swing high (the last lower high).
- An MSS only counts if a displacement made it (2.3). An MSS without displacement means no trade. [doc]

### 2.3 Displacement [doc]
All three must hold, on 5m candles:
1. 3 or more candles in a row in the same direction (close > open for up). [doc]
2. Each candle's body is at least **70%** of its high–low range. [doc]
3. The run leaves at least one fair value gap (2.4). [doc] The gap's first candle (C1) may be the candle just before the run, as in the classic order block → displacement picture.

Plus one **[lead]** rule for "bodies significantly larger than recent candles": the average body of the run is at least **1.5×** the average body of the 20 candles before it.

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
Grid option, one of:
- **Overnight range:** high and low of the 1H bars from 18:00 ET the evening before up to 09:00 ET. [lead] It stops at 09:00 because only hourly bars exist before 9:30.
- **Recent 1H consolidation:** high and low of the last **3** completed 1H bars, used only if that range is no wider than **1.5×** the average 1H bar range of the last 24 bars, so it is a real sideways range. **[lead]** Recomputed each hour.

### Phase 2: sweep of the range low
- During regular hours, price trades at least 1 tick **below** the range low. [doc]
- It's a sweep, not a breakdown, only if a 5m candle closes back **above** the range low within **3** candles (15 minutes) of the first pierce. **[lead]** Otherwise the setup is off for that side of the range today.
- Sweep low = the lowest price from the pierce until the MSS.

### Phase 3: structure flip with displacement
- After the sweep, a bullish displacement (2.3) closes above the most recent 5m swing high. That is the MSS. [doc]
- Must happen within **60 minutes** of the sweep. **[lead]**

### Phase 4: entry on the retest
- Entry zone (grid option): the **FVG** left by the displacement (the first one, if several), or the **OB** before it. [doc]
- Place a **limit buy at the CE** (50%) of that zone once the MSS candle closes. [doc]
- The CE must sit in the **lower half** of the move from the sweep low to the displacement high (buy in discount). [doc] Otherwise skip.
- Fill rule: filled only when a trade prints **below** the limit price (traded through), because a touch may not reach the back of the queue.
- Cancel the order if: the kill zone ends; price reaches the target first; a 5m candle closes below the zone's far edge; or price trades below the sweep low.

### Stop
- **2 ticks below the sweep low.** [doc] says "below the sweep low"; the 2-tick buffer is **[lead]**.

### Phase 5: target
Grid option, one of:
- **Other side of the range:** the range high. [doc T1]
- **Recent 4H high:** the nearest high above the entry among the last **6** completed 4H bars (about one day). **[lead]** This is the trader's "recent 4H highs or lows". If none is above the entry, there is no trade.

Reward-to-risk check: (target − entry) ÷ (entry − stop) must be at least **2.0**, or there is no trade. [doc]

### When
- The structure flip and the fill must both happen inside a kill zone. [doc ch. 07]
  - NY AM: **9:30–11:00 ET**
  - NY PM: **13:30–15:30 ET**
- Grid option: AM only, or AM and PM.
- Each side of a range can be traded once per day. **[lead]**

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

## 6. Grid (32 combos)

| Setting | Options |
|---|---|
| Range | overnight · recent 1H consolidation |
| Target | other side of range · recent 4H high/low |
| Entry zone | FVG CE · OB CE |
| Bias strictness | \|score\| ≥ 4 · \|score\| ≥ 2 |
| Kill zones | AM only · AM + PM |

## 7. Pass rules (fixed before the grid runs)
Judged on in-sample data (2026-05-27 → 09-26) only:
1. The account never blows up.
2. Expectancy > $0 per trade after costs.
3. Profit factor ≥ 1.3.
4. Fewer than 30 trades: flagged as a small sample.

Combos that pass are checked once on 2026-09-27 → 11-27. The final yes/no uses December 2026 data.

---

## 8. Questions for the trader
1. Swing = 2 candles each side on 5m. Is that what "significant" means to you, or do you read swings on 15m?
2. Displacement bodies 1.5× the recent average: too strict or too loose?
3. Sweep must close back inside within 15 minutes: does that match what you see?
4. Overnight range: does Asia + London (18:00–09:00) match the range you mark, or do you use a different window?
5. "Recent 4H high/low" as the target: the nearest one within the last day? Or the last 4H swing point?
6. Is there anything you check before entering that isn't in this file (volume, the DOM, news, day of week)?
7. Displacement compares candle bodies with the previous 20 candles, but our trade data starts at 9:30, so 20 five-minute candles don't exist until about 11:10. Until then the bot compares with however many candles there are since 9:30. Is that OK, or should the opening range count differently?
