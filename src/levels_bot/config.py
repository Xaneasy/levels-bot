"""Trader-tunable settings: shipped defaults overlaid key by key with an optional user TOML."""

import tomllib
from dataclasses import dataclass, fields
from datetime import time
from pathlib import Path

DEFAULT_PATH = Path(__file__).with_name("config.default.toml")


@dataclass(frozen=True, slots=True)
class Instrument:
    tick_size: float
    point_value: float
    commission_per_side: float


@dataclass(frozen=True, slots=True)
class RiskCfg:
    max_loss_per_trade: float
    max_daily_loss: float
    max_trades_per_day: int
    risk_pct: float  # 0 = fixed max_loss_per_trade; else compounding: risk this share of the current balance per trade

    def __post_init__(self):
        if isinstance(self.risk_pct, bool) or not isinstance(self.risk_pct, (int, float)) or not 0 <= self.risk_pct < 1:
            raise ValueError(f"risk.risk_pct must be a number in [0, 1), got {self.risk_pct!r}")


@dataclass(frozen=True, slots=True)
class AccountCfg:
    start_balance: float


@dataclass(frozen=True, slots=True)
class GridCfg:
    """STRATEGY.md section 7 pass rules (in-sample); not yet confirmed by the trader."""
    min_trades: int  # fewer in-sample trades = small-sample flag
    min_expectancy: float  # $ per trade after costs; must be strictly above
    min_profit_factor: float


@dataclass(frozen=True, slots=True)
class StrategyCfg:
    """STRATEGY.md section 6 grid options, then the numeric rule parameters (section 2-5)."""
    setup: str  # mmm | keylevel | sweep: which strategy the engine runs
    flow_min: float  # 0 = filter off, else a ratio >= 1.0 (grid uses each candle size's top-10% ratio)
    target: str  # range | 4h_session
    zone: str  # fvg | ob
    bias_min: int  # 2 | 4 (0 = bias filter off, key-level only)
    killzones: str  # am | ampm
    bias_time: time
    bias_lower: float
    bias_upper: float
    bias_lookback: int
    am_start: time
    am_end: time
    pm_start: time
    pm_end: time
    swing_n: int
    disp_min_run: int
    disp_body_ratio: float
    fvg_min_ticks: int
    sweep_pierce_ticks: int
    mss_window_minutes: int
    stop_buffer_ticks: int
    min_rr: float
    consol_bars: int
    consol_max_mult: float
    consol_avg_bars: int
    model: str  # free label copied into grid results (barebone models); not validated
    kl_levels: str  # 4h | wm | all | d4h (prior day H/L + 4H); sweep always uses d4h
    kl_hit_ticks: int
    kl_confirm_bars: int  # 30m candles to confirm a hit, the hit candle included
    kl_target_bars: int  # completed 1H bars searched for the target swing
    kl_trend: str  # off | with_open: only trade the side of the move since the RTH open
    kl_side: str  # both | respected | disrespected: which trigger kinds are traded
    kl_stop: str  # candle | "8" | "16" (points from the entry reference)
    kl_target: str  # swing | 1R | 2R | level (2 ticks before the next key level)
    p_min: float  # confidence model (section 10): fire only at or above this chance of +1R
    kelly_lambda: float  # fraction of the Kelly bet taken
    f_cap: float  # max fraction of the account risked per trade
    conf_w0: float  # neuron bias
    conf_alone: list  # 7 pessimistic "alone" hit rates: bias, sweep, flip, pd array, premium/discount, flow, room
    flip_seed: str  # off | overnight: flip model v2 seeds the 15m series from 1-minute bars (section 11b)
    v3_c_min: float  # v3 (section 12): trade when the confidence C is at least this
    v3_c_hi: float | str  # "off" or C in [-1, 1]: a plan with C at or above it is sized up by v3_hi_mult
    v3_hi_mult: float  # >= 1
    v3_hi_mode: str  # risk: scale max_loss_per_trade | qty: scale the 1x contract count (the 1x trade must still fit)
    v3_w: list  # v3 layer weights [w_H, w_L, w_K]
    v3_entry: str  # market | retest
    v3_htf: bool  # extra gate: bias score x d >= 2 and pre-market move h2 >= 0
    v3_stop_tf: str  # 15m | 5m: which timeframe's swing / ATR sets the v3 stop S (5m falls back to 15m when it has no swing yet)
    v3_limit_frac: float  # [0, 1]: retest limit depth in the zone from the near edge (0.5 = CE / midpoint, 1 = far edge)
    trail_r_after: float  # 0 = off; else the ladder stop trails once the best price is this many R in favour
    trail_r_dist: float  # > 0: the R-trail sits this many R behind the best price
    v3_fw: list  # v3 sweep (section 13): 9 factor weights h1..k3, normalised to sum 1; [] = use the layer weights v3_w
    exit_mode: str  # section 15: v3 (section 12 management) | ladder
    tp_mode: str  # c50 | tiers
    tp_min_r: float
    tp_fallback_r: float
    f_lo: float
    f_hi: float
    p_lo: float
    p_hi: float
    lock: float
    trail: str  # none | level | swing15 | swing5
    trail_buf: int  # ticks
    tp_front: int  # ticks: a key-level TP sits this far before the level
    late_trail: str  # "off" (not "": a blank csv field reads as a torn row in the sweep) or "HH:MM" ET: from then the stop also trails 5m swings (protects trades heading for the flatten)
    tp_r_hi: float  # 0 = off; else the minimum target distance (R) at C_rel 1, scaled from tp_min_r at C_rel 0
    fractional: bool  # research only

    def __post_init__(self) -> None:
        if not (self.flow_min == 0 or self.flow_min >= 1.0):
            raise ValueError(f"strategy.flow_min must be 0 (off) or >= 1.0, got {self.flow_min!r}")
        for name, ok in (("target", ("range", "4h_session")),
                         ("zone", ("fvg", "ob")), ("bias_min", (0, 2, 4)), ("killzones", ("am", "ampm")),
                         ("setup", ("mmm", "keylevel", "sweep", "confidence", "flip", "v3")), ("kl_levels", ("4h", "wm", "all", "d4h")),
                         ("kl_trend", ("off", "with_open")), ("kl_side", ("both", "respected", "disrespected")),
                         ("kl_stop", ("candle", "8", "16")), ("kl_target", ("swing", "1R", "2R", "level")), ("flip_seed", ("off", "overnight")),
                         ("v3_entry", ("market", "retest")), ("v3_hi_mode", ("risk", "qty")), ("exit_mode", ("v3", "ladder")), ("v3_stop_tf", ("15m", "5m", "zone")), ("tp_mode", ("c50", "tiers")),
                         ("trail", ("none", "level", "swing15", "swing5"))):
            if getattr(self, name) not in ok:
                raise ValueError(f"strategy.{name} must be one of {ok}, got {getattr(self, name)!r}")
        if not 0 < self.p_min < 1:
            raise ValueError(f"strategy.p_min must be in (0, 1), got {self.p_min!r}")
        if not 0 < self.kelly_lambda <= 1:
            raise ValueError(f"strategy.kelly_lambda must be in (0, 1], got {self.kelly_lambda!r}")
        if not 0 < self.f_cap < 1:  # f = 1 would make ln(1 - f) blow up
            raise ValueError(f"strategy.f_cap must be in (0, 1), got {self.f_cap!r}")
        if not isinstance(self.conf_w0, (int, float)) or isinstance(self.conf_w0, bool):
            raise ValueError(f"strategy.conf_w0 must be a number, got {self.conf_w0!r}")
        a = self.conf_alone
        if not (isinstance(a, list) and len(a) == 7 and all(isinstance(x, (int, float)) and 0 < x < 1 for x in a)):
            raise ValueError(f"strategy.conf_alone must be 7 rates in (0, 1), got {a!r}")
        if not (isinstance(self.v3_w, list) and len(self.v3_w) == 3 and all(isinstance(x, (int, float)) and x >= 0 for x in self.v3_w)):
            raise ValueError(f"strategy.v3_w must be 3 non-negative weights [H, L, K], got {self.v3_w!r}")
        fw = self.v3_fw
        if fw and not (isinstance(fw, list) and len(fw) == 9 and all(isinstance(x, (int, float)) and x >= 0 for x in fw)
                       and sum(fw) > 0):
            raise ValueError(f"strategy.v3_fw must be empty or 9 non-negative weights with a positive sum, got {fw!r}")
        if self.v3_c_hi != "off" and (not isinstance(self.v3_c_hi, (int, float)) or isinstance(self.v3_c_hi, bool)
                                      or not -1 <= self.v3_c_hi <= 1):
            raise ValueError(f"strategy.v3_c_hi must be \"off\" or a number in [-1, 1], got {self.v3_c_hi!r}")
        if not isinstance(self.v3_hi_mult, (int, float)) or isinstance(self.v3_hi_mult, bool) or self.v3_hi_mult < 1:
            raise ValueError(f"strategy.v3_hi_mult must be a number >= 1, got {self.v3_hi_mult!r}")
        if not isinstance(self.v3_c_min, (int, float)) or isinstance(self.v3_c_min, bool) or not -1 <= self.v3_c_min <= 1:
            raise ValueError(f"strategy.v3_c_min must be a number in [-1, 1], got {self.v3_c_min!r}")
        if not isinstance(self.v3_htf, bool):
            raise ValueError(f"strategy.v3_htf must be true or false, got {self.v3_htf!r}")
        for name in ("tp_min_r", "tp_fallback_r"):
            if not isinstance(getattr(self, name), (int, float)) or getattr(self, name) <= 0:
                raise ValueError(f"strategy.{name} must be a positive number, got {getattr(self, name)!r}")
        for name in ("f_lo", "f_hi"):
            if not isinstance(getattr(self, name), (int, float)) or not 0 < getattr(self, name) <= 1:
                raise ValueError(f"strategy.{name} must be in (0, 1], got {getattr(self, name)!r}")
        for name in ("p_lo", "p_hi"):
            if not isinstance(getattr(self, name), (int, float)) or not 0 < getattr(self, name) <= 1:
                raise ValueError(f"strategy.{name} must be in (0, 1], got {getattr(self, name)!r}")
        # lock < 1 keeps the locked stop strictly behind the trigger price, so it can't fire on the print that set it;
        # lock < 0 only cuts risk (stop between the original stop and entry), and the partial never loosens the stop
        if not isinstance(self.lock, (int, float)) or isinstance(self.lock, bool) or not -1 < self.lock < 1:
            raise ValueError(f"strategy.lock must be in (-1, 1), got {self.lock!r}")
        if self.late_trail != "off":
            try:
                time.fromisoformat(self.late_trail)
            except (TypeError, ValueError):
                raise ValueError(f"strategy.late_trail must be \"off\" or \"HH:MM\", got {self.late_trail!r}") from None
        if not isinstance(self.tp_r_hi, (int, float)) or isinstance(self.tp_r_hi, bool) or self.tp_r_hi < 0:
            raise ValueError(f"strategy.tp_r_hi must be 0 (off) or a positive number, got {self.tp_r_hi!r}")
        # the fallback shifts by (tp_r_hi - tp_min_r) x C_rel; at C_rel 1 it must still sit beyond entry
        if self.tp_r_hi and self.tp_fallback_r + self.tp_r_hi - self.tp_min_r <= 0:
            raise ValueError("strategy.tp_fallback_r + tp_r_hi - tp_min_r must be > 0, or the fallback target "
                             f"crosses entry at full confidence; got {self.tp_fallback_r}, {self.tp_r_hi}, {self.tp_min_r}")
        if not isinstance(self.tp_front, int) or isinstance(self.tp_front, bool) or self.tp_front < 0:
            raise ValueError(f"strategy.tp_front must be a non-negative integer, got {self.tp_front!r}")
        if not isinstance(self.trail_buf, int) or isinstance(self.trail_buf, bool) or self.trail_buf < 0:
            raise ValueError(f"strategy.trail_buf must be a non-negative integer, got {self.trail_buf!r}")
        num = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool)
        if not (num(self.v3_limit_frac) and 0 <= self.v3_limit_frac <= 1):
            raise ValueError(f"strategy.v3_limit_frac must be a number in [0, 1], got {self.v3_limit_frac!r}")
        if not (num(self.trail_r_after) and self.trail_r_after >= 0):
            raise ValueError(f"strategy.trail_r_after must be 0 (off) or a positive number, got {self.trail_r_after!r}")
        if self.trail_r_after > 0 and self.exit_mode != "ladder":  # only the ladder reads it: a silent no-op otherwise
            raise ValueError("strategy.trail_r_after needs exit_mode = \"ladder\"")
        if not (num(self.trail_r_dist) and self.trail_r_dist > 0):
            raise ValueError(f"strategy.trail_r_dist must be a positive number, got {self.trail_r_dist!r}")
        if not isinstance(self.fractional, bool):
            raise ValueError(f"strategy.fractional must be true or false, got {self.fractional!r}")
        if self.bias_min == 0 and self.setup not in ("keylevel", "sweep", "flip", "v3"):
            raise ValueError("strategy.bias_min 0 (bias filter off) is only valid for setup 'keylevel', 'sweep', 'flip' or 'v3'")


@dataclass(frozen=True, slots=True)
class Config:
    symbol: str
    slippage_ticks: int
    min_stop_ticks: int
    max_stop_ticks: int  # 0 = off; else skip signals whose stop is farther than this from the entry price
    flatten: time
    risk: RiskCfg
    account: AccountCfg
    strategy: StrategyCfg
    grid: GridCfg
    instruments: dict[str, Instrument]

    @property
    def instrument(self) -> Instrument:
        return self.instruments[self.symbol]


_SECTIONS = {"risk": RiskCfg, "account": AccountCfg, "strategy": StrategyCfg, "grid": GridCfg}
_STRATEGY_TIMES = ("bias_time", "am_start", "am_end", "pm_start", "pm_end")


def _merge(base: dict, over: dict) -> dict:
    return {k: _merge(base[k], v) if isinstance(v, dict) and isinstance(base.get(k), dict) else v
            for k, v in {**base, **over}.items()}


def _make(cls, data: dict, where: str):
    names = {f.name for f in fields(cls)}
    if bad := set(data) - names:
        raise ValueError(f"unknown config key(s) in {where}: {sorted(bad)}")
    if miss := names - set(data):
        raise ValueError(f"missing config key(s) in {where}: {sorted(miss)}")
    return cls(**data)


def load_config(path: str | Path | None = None, overrides: dict | None = None) -> Config:
    data = tomllib.loads(DEFAULT_PATH.read_text())
    if path is not None:
        data = _merge(data, tomllib.loads(Path(path).read_text()))
    if overrides:
        data = _merge(data, overrides)
    insts = {k: _make(Instrument, v, f"instruments.{k}") for k, v in data.pop("instruments").items()}
    for name, cls in _SECTIONS.items():
        if not isinstance(data.get(name), dict):
            raise ValueError(f"config section [{name}] must be a table")
        if name == "strategy":
            for k in _STRATEGY_TIMES:
                if k in data[name]:
                    data[name][k] = time.fromisoformat(data[name][k])
        data[name] = _make(cls, data[name], name)
    data["flatten"] = time.fromisoformat(data["flatten"])
    cfg = _make(Config, {**data, "instruments": insts}, "top level")
    if not isinstance(cfg.max_stop_ticks, int) or isinstance(cfg.max_stop_ticks, bool) or cfg.max_stop_ticks < 0:
        raise ValueError(f"max_stop_ticks must be a non-negative integer, got {cfg.max_stop_ticks!r}")
    if cfg.symbol not in insts:
        raise ValueError(f"unknown instrument {cfg.symbol!r}; known: {sorted(insts)}")
    return cfg
