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
class Config:
    symbol: str
    slippage_ticks: int
    min_stop_ticks: int
    flatten: time
    risk: RiskCfg
    account: AccountCfg
    instruments: dict[str, Instrument]

    @property
    def instrument(self) -> Instrument:
        return self.instruments[self.symbol]


_SECTIONS = {"risk": RiskCfg, "account": AccountCfg}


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
        data[name] = _make(cls, data[name], name)
    data["flatten"] = time.fromisoformat(data["flatten"])
    cfg = _make(Config, {**data, "instruments": insts}, "top level")
    if cfg.symbol not in insts:
        raise ValueError(f"unknown instrument {cfg.symbol!r}; known: {sorted(insts)}")
    return cfg
