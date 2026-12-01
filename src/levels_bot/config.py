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

    def __post_init__(self) -> None:
        if not (self.flow_min == 0 or self.flow_min >= 1.0):
            raise ValueError(f"strategy.flow_min must be 0 (off) or >= 1.0, got {self.flow_min!r}")
        for name, ok in (("target", ("range", "4h_session")),
                         ("zone", ("fvg", "ob")), ("bias_min", (0, 2, 4)), ("killzones", ("am", "ampm")),
                         ("setup", ("mmm", "keylevel", "sweep")), ("kl_levels", ("4h", "wm", "all", "d4h")),
                         ("kl_trend", ("off", "with_open")), ("kl_side", ("both", "respected", "disrespected")),
                         ("kl_stop", ("candle", "8", "16")), ("kl_target", ("swing", "1R", "2R", "level"))):
            if getattr(self, name) not in ok:
                raise ValueError(f"strategy.{name} must be one of {ok}, got {getattr(self, name)!r}")
        if self.bias_min == 0 and self.setup not in ("keylevel", "sweep"):
            raise ValueError("strategy.bias_min 0 (bias filter off) is only valid for setup 'keylevel' or 'sweep'")


@dataclass(frozen=True, slots=True)
class Config:
    symbol: str
    slippage_ticks: int
    min_stop_ticks: int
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
    if cfg.symbol not in insts:
        raise ValueError(f"unknown instrument {cfg.symbol!r}; known: {sorted(insts)}")
    return cfg
