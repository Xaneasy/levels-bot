import pytest

from levels_bot.config import load_config


def test_defaults():
    c = load_config()
    assert c.symbol == "MES" and c.instrument.tick_size == 0.25 and c.instrument.point_value == 5
    assert (c.risk.max_loss_per_trade, c.risk.max_daily_loss, c.risk.max_trades_per_day) == (400, 800, 2)
    assert c.account.start_balance == 3000
    assert (c.min_stop_ticks, c.slippage_ticks) == (4, 1)
    assert str(c.flatten) == "15:55:00"
    assert {k: v.commission_per_side for k, v in c.instruments.items()} == {
        "ES": 2.5, "MES": 0.75, "NQ": 2.5, "MNQ": 0.75}


def test_user_file_overrides_key_by_key(tmp_path):
    p = tmp_path / "c.toml"
    p.write_text('symbol = "MNQ"\n[risk]\nmax_daily_loss = 250\n')
    c = load_config(p)
    assert c.instrument.point_value == 2
    assert c.risk.max_daily_loss == 250 and c.risk.max_loss_per_trade == 400  # untouched key kept


@pytest.mark.parametrize("text, msg", [
    ("bogus = 1\n", "unknown config key"),
    ("[risk]\nmax_loss = 5\n", "unknown config key"),
    ('symbol = "CL"\n', "unknown instrument"),
    ("[delta]\nwindow_s = 30\n", "unknown config key"),  # an old v1 strategy file fails loudly
])
def test_bad_config_raises(tmp_path, text, msg):
    p = tmp_path / "c.toml"
    p.write_text(text)
    with pytest.raises(ValueError, match=msg):
        load_config(p)


def test_overrides_merge_after_file(tmp_path):
    p = tmp_path / "c.toml"
    p.write_text("min_stop_ticks = 3\n[risk]\nmax_daily_loss = 250\n")
    c = load_config(p, {"min_stop_ticks": 6, "risk": {"max_trades_per_day": 2}})
    assert (c.min_stop_ticks, c.risk.max_daily_loss, c.risk.max_trades_per_day) == (6, 250, 2)


def test_keylevel_options_validated():
    s = load_config().strategy
    assert (s.setup, s.kl_levels, s.kl_hit_ticks, s.kl_confirm_bars, s.kl_target_bars) == ("mmm", "all", 1, 2, 24)
    assert load_config(None, {"strategy": {"setup": "keylevel", "bias_min": 0}}).strategy.bias_min == 0
    assert (s.kl_trend, s.kl_side, s.kl_stop, s.kl_target) == ("off", "both", "candle", "swing")
    for bad in ({"setup": "x"}, {"kl_levels": "weekly"}, {"bias_min": 1}, {"kl_trend": "against"},
                {"kl_side": "neither"}, {"kl_stop": "12"}, {"kl_stop": 8}, {"kl_target": "3R"}):
        with pytest.raises(ValueError, match="must be one of"):
            load_config(None, {"strategy": bad})


def test_bias_filter_off_only_for_keylevel():
    with pytest.raises(ValueError, match="bias_min 0"):
        load_config(None, {"strategy": {"setup": "mmm", "bias_min": 0}})


def test_flow_min_is_off_or_a_ratio_of_at_least_one():
    for ok in (0.0, 1.0, 1.1, 1.23):
        assert load_config(None, {"strategy": {"flow_min": ok}}).strategy.flow_min == ok
    for bad in (0.5, -1.0):
        with pytest.raises(ValueError, match="flow_min"):
            load_config(None, {"strategy": {"flow_min": bad}})


def test_v3_hi_sizing_options_validated():
    s = load_config().strategy
    assert (s.v3_c_hi, s.v3_hi_mult, s.v3_hi_mode) == ("off", 1.0, "risk")
    assert load_config(None, {"strategy": {"v3_c_hi": 0.5, "v3_hi_mult": 2, "v3_hi_mode": "qty"}}).strategy.v3_c_hi == 0.5
    for bad, msg in (({"v3_c_hi": 1.5}, "v3_c_hi"), ({"v3_c_hi": "on"}, "v3_c_hi"), ({"v3_c_hi": True}, "v3_c_hi"),
                     ({"v3_hi_mult": 0.5}, "v3_hi_mult"), ({"v3_hi_mult": "2"}, "v3_hi_mult"),
                     ({"v3_hi_mode": "x"}, "must be one of")):
        with pytest.raises(ValueError, match=msg):
            load_config(None, {"strategy": bad})


@pytest.mark.parametrize("bad", [{"strategy": {"v3_stop_tf": "1h"}}, {"strategy": {"v3_limit_frac": 1.5}},
                                 {"strategy": {"v3_limit_frac": -0.1}}, {"strategy": {"trail_r_after": -1}},
                                 {"strategy": {"trail_r_dist": 0}}, {"strategy": {"trail_r_after": True}},
                                 {"max_stop_ticks": -1}, {"max_stop_ticks": 2.5}])
def test_sizing_exit_options_validated(bad):
    with pytest.raises(ValueError):
        load_config(None, bad)


def test_sizing_exit_option_defaults_are_off():
    c = load_config()
    s = c.strategy
    assert (c.max_stop_ticks, s.v3_stop_tf, s.v3_limit_frac, s.trail_r_after, s.trail_r_dist) == (0, "15m", 0.5, 0.0, 1.0)


def test_trail_r_needs_the_ladder():
    with pytest.raises(ValueError, match="ladder"):
        load_config(None, {"strategy": {"trail_r_after": 1.0, "exit_mode": "v3"}})
    assert load_config(None, {"strategy": {"trail_r_after": 1.0, "exit_mode": "ladder"}}).strategy.trail_r_after == 1.0
    assert load_config(None, {"strategy": {"v3_stop_tf": "zone"}}).strategy.v3_stop_tf == "zone"


@pytest.mark.parametrize("bad", [-0.1, 1.0, True, "5%"])
def test_risk_pct_validated(bad):
    with pytest.raises(ValueError, match="risk_pct"):
        load_config(None, {"risk": {"risk_pct": bad}})
