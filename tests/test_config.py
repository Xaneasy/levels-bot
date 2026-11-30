import pytest

from levels_bot.config import load_config


def test_defaults():
    c = load_config()
    assert c.symbol == "ES" and c.instrument.tick_size == 0.25 and c.instrument.point_value == 50
    assert (c.delta.window_s, c.delta.influx_pct, c.delta.min_volume) == (30, 0.70, 100)
    assert (c.risk.max_loss_per_trade, c.risk.max_daily_loss, c.risk.max_trades_per_day) == (500, 1000, 5)
    assert (c.swing.min_move_ticks, c.at_level_ticks, c.stop_ticks, c.slippage_ticks) == (50, 2, 4, 1)
    assert str(c.flatten) == "15:55:00"
    assert {k: v.commission_per_side for k, v in c.instruments.items()} == {
        "ES": 2.5, "MES": 0.75, "NQ": 2.5, "MNQ": 0.75}


def test_user_file_overrides_key_by_key(tmp_path):
    p = tmp_path / "c.toml"
    p.write_text('symbol = "MNQ"\n[risk]\nmax_daily_loss = 250\n')
    c = load_config(p)
    assert c.instrument.point_value == 2
    assert c.risk.max_daily_loss == 250 and c.risk.max_loss_per_trade == 500  # untouched key kept


@pytest.mark.parametrize("text, msg", [
    ("bogus = 1\n", "unknown config key"),
    ("[risk]\nmax_loss = 5\n", "unknown config key"),
    ('symbol = "CL"\n', "unknown instrument"),
])
def test_bad_config_raises(tmp_path, text, msg):
    p = tmp_path / "c.toml"
    p.write_text(text)
    with pytest.raises(ValueError, match=msg):
        load_config(p)


def test_overrides_merge_after_file(tmp_path):
    p = tmp_path / "c.toml"
    p.write_text("stop_ticks = 3\n[delta]\nwindow_s = 20\n")
    c = load_config(p, {"stop_ticks": 4, "delta": {"influx_pct": 0.6}, "strategy": {"median": "poc"}})
    assert (c.stop_ticks, c.delta.window_s, c.delta.influx_pct) == (4, 20, 0.6)
    assert (c.strategy.reentry, c.strategy.target, c.strategy.median) == ("allow", "nearest", "poc")


@pytest.mark.parametrize("key", ["reentry", "target", "median", "stop"])
def test_bad_strategy_value_raises(key):
    with pytest.raises(ValueError, match=f"strategy.{key}.*one of"):
        load_config(overrides={"strategy": {key: "nope"}})


def test_new_stop_and_target_modes_load():
    c = load_config(overrides={"min_stop_ticks": 6, "strategy": {"stop": "ratio3", "target": "r2"}})
    assert (c.min_stop_ticks, c.strategy.stop, c.strategy.target) == (6, "ratio3", "r2")
    d = load_config()
    assert (d.min_stop_ticks, d.strategy.stop) == (4, "fixed")
