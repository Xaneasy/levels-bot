import shutil
import tomllib
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from levels_bot import analysis, grid, main
from levels_bot.config import load_config
from levels_bot.data import load
from levels_bot.types import ClosedTrade

FX = Path(__file__).parent / "fixtures"
NAMES = ["bounce", "bounce_trend", "break", "break_trend", "confidence", "flip", "flip_v2", "keylevel", "mmm", "sweep",
         "v3_base", "v3_htf", "v3_premarket", "v3_retest", "v3_strict", "v4_blend", "v4_focus", "v4_robust", "v5_blend", "v5_focus", "v5_robust", "v6_fused", "v7_buffer", "v7_deep100", "v7_deep75", "v7_guard", "v7_guard_run8", "v7_run8", "v7_stop5m", "v7_tp6", "v7_tp8", "v7_zone", "v7_zone_run8", "v7_zone_tp6", "v8_guard", "v8_guard_run8"]


def test_model_files_present():
    assert analysis.model_names() == NAMES


@pytest.mark.parametrize("name", [n for n in NAMES if n != "confidence"])
def test_model_file_loads(name):
    cfg = analysis.model_config(name)
    assert cfg.strategy.model == name


def test_confidence_loads_once_setup_exists():
    try:
        cfg = analysis.model_config("confidence")
    except ValueError as e:
        pytest.skip(f"waits for T15.2: {e}")
    assert cfg.strategy.setup == "confidence"


def test_flip_model_is_the_locked_section_11_setup():
    c = analysis.model_config("flip")
    assert (c.strategy.setup, c.strategy.killzones, c.strategy.bias_min) == ("flip", "ampm", 0)
    assert (c.risk.max_loss_per_trade, c.risk.max_trades_per_day, c.risk.max_daily_loss) == (150, 2, 800)
    assert str(c.flatten) == "15:55:00" and c.account.start_balance == 3000


def test_barebone_files_are_the_locked_m14_settings():
    want = {"bounce": ("keylevel", "respected", "off"), "break": ("keylevel", "disrespected", "off"),
            "bounce_trend": ("keylevel", "respected", "with_open"),
            "break_trend": ("keylevel", "disrespected", "with_open"), "sweep": ("sweep", "both", "off")}
    for n, (setup, side, trend) in want.items():
        s = tomllib.loads((grid.MODELS_DIR / f"{n}.toml").read_text())["strategy"]
        assert s == {"setup": setup, "model": n, "kl_levels": "d4h", "kl_side": side, "kl_trend": trend,
                     "kl_stop": "8", "kl_target": "level", "flow_min": 0.0, "bias_min": 0, "killzones": "ampm"}
    assert [c["strategy"]["model"] for c in grid.grid_for("barebone")] == list(want)


def test_unknown_model_and_noblow():
    with pytest.raises(ValueError, match="unknown model"):
        analysis.model_config("nope")
    assert analysis.model_config("bounce").account.start_balance == 3000


@pytest.fixture
def fixture_days(tmp_path):
    src = tmp_path / "es_trades_2026-03-10_0930-1030.dbn.zst"
    shutil.copy(FX / src.name, src)
    npz = grid.prep_day(src)
    z = dict(np.load(npz))
    iid = int(z["instrument_id"][0])
    z["ts_ns"] = z["ts_ns"] + 86400 * 10**9  # a second day, time-ordered after the first (day 1 is warm-up)
    npz2 = tmp_path / "day2.npz"
    np.savez(npz2, **z)
    bars = load(FX / "es_ohlcv-1h_2026-01-05_2026-03-11.dbn.zst").to_df()
    return [(date(2026, 3, 10), npz, iid), (date(2026, 3, 11), npz2, iid)], bars


def test_replay_count_matches_direct_engine_run(fixture_days):
    days, bars = fixture_days
    for name in ("bounce", "sweep", "keylevel"):
        rows, events = analysis.replay(analysis.model_config(name), days, bars)
        direct = grid.run_combo(tomllib.loads((grid.MODELS_DIR / f"{name}.toml").read_text()), days, bars, date(2099, 1, 1))
        assert len(rows) == direct["is_count"]
        assert isinstance(events, list)


def test_noblow_replay_rows_match_when_the_account_never_blows(fixture_days):
    days, bars = fixture_days
    for name in ("bounce", "sweep", "keylevel"):
        cfg = analysis.model_config(name)
        assert analysis.replay(cfg, days, bars, noblow=True)[0] == analysis.replay(cfg, days, bars)[0]
    assert analysis.model_config("bounce").account.start_balance == 3000


def test_trade_rows_columns_and_summary(fixture_days):
    days, bars = fixture_days
    iid = days[0][2]
    d = date(2026, 3, 10)
    ns = lambda hh, mm: int(pd.Timestamp(f"2026-03-10 {hh:02d}:{mm:02d}", tz="America/New_York").tz_convert("UTC").value)
    tns = np.array([ns(10, m) for m in range(0, 60)], "int64")
    px = 5000.0 + np.arange(60) * 0.25 - np.where(np.arange(60) > 30, np.arange(60) - 30, 0) * 0.5
    t = ClosedTrade("long", 1, int(tns[5]), float(px[5]), int(tns[40]), float(px[40]), "stop", 1.5, -20.0)
    ev = [{"type": "entry", "ts_ns": t.entry_ts_ns, "stop": px[5] - 2, "target": px[5] + 3, "level": "D_high", "kind": "bounce"}]
    rows = analysis.trade_rows([t], ev, {d: (tns, px, iid)}, bars)
    assert len(rows) == 1
    assert {"mae_ticks", "mfe_ticks", "heat_before_1R_ticks", "better_entry_30m_ticks", "best_exit_before_stop_ticks",
            "exit_capture_pct", "next_level", "back_to_entry_60m_after_stop", "with_day_move"} <= rows[0].keys()
    assert rows[0]["risk_ticks"] == 8 and rows[0]["pnl"] == -20.0 and rows[0]["exit"] == "stop"
    text = analysis.summary("x", rows)
    assert "=== x: 1 trades" in text and "net $-20" in text
    assert "no trades" in analysis.summary("x", [])


def test_run_model_output_layout(monkeypatch, tmp_path, fixture_days):
    days, bars = fixture_days
    monkeypatch.setattr(analysis, "find_days", lambda *a, **k: (days, 0))
    monkeypatch.setattr(analysis, "load", lambda p: type("L", (), {"to_df": lambda self: bars})())
    text, out = analysis.run_model("bounce", date(2026, 3, 10), date(2026, 3, 11), "b", noblow=True, root=tmp_path)
    assert out == tmp_path / "bounce" / "2026-03-10_2026-03-11_noblow"
    assert (out / "journal.jsonl").exists() and (out / "summary.txt").read_text() == text
    assert "no trades" in text and not (out / "trades.csv").exists()


def test_cli_run_args(monkeypatch, capsys):
    seen = []
    monkeypatch.setattr(analysis, "run_model", lambda *a, **k: seen.append((a, k)) or ("SUMMARY", Path("o")))
    base = ["run", "--start", "2026-07-28", "--end", "2026-11-27", "--bars", "b"]
    assert main(base + ["--model", "bounce", "--noblow"]) == 0
    assert seen[0][0] == ("bounce", date(2026, 7, 28), date(2026, 11, 27), "b", ("ES.v.0",), True)
    assert "SUMMARY" in capsys.readouterr().out
    assert main(["run", "--model", "bounce", "--start", "2026-07-28", "--end", "2026-12-01", "--bars", "b"]) == 1
    assert main(base + ["--model", "nope"]) == 1
    assert "unknown model" in capsys.readouterr().err
