# Trade analysis

## v6_fused__own

63 trades, net $3,055, win 59%, PF 2.49, avg R 0.46

### by exit
```
          n  win%    net$   avg$  avgR    PF
exit                                        
flatten  41    76  2670.0   65.1  0.60  9.94
stop     17     6 -1466.0  -86.2 -0.84  0.16
target    5   100  1850.0  370.1  3.74   inf
```

### by hour
```
       n  win%    net$   avg$  avgR    PF
hour                                     
09    21    52  1765.0   84.1  0.78  2.87
10    21    67   673.0   32.0  0.28  1.93
11     2     0  -157.0  -78.4 -0.90  0.00
13     3    67   304.0  101.4  1.10  3.48
14    14    64   466.0   33.3  0.35  5.78
15     2    50     3.0    1.6  0.02  1.42
```

### by side
```
        n  win%    net$  avg$  avgR    PF
side                                     
long   39    64  2727.0  69.9  0.64  3.54
short  24    50   328.0  13.7  0.17  1.34
```

### by C_tercile
```
            n  win%    net$  avg$  avgR    PF
C_tercile                                    
low        21    62   948.0  45.1  0.37  2.81
mid        21    57   677.0  32.2  0.26  2.18
high       21    57  1430.0  68.1  0.75  2.50
```

### by with_day_move
```
                n  win%    net$  avg$  avgR    PF
with_day_move                                    
False           2     0  -133.0 -66.5 -0.57  0.00
True           61    61  3188.0  52.3  0.49  2.66
```

### by wait_bin
```
           n  win%   net$  avg$  avgR     PF
wait_bin                                    
<=2m      20    65  856.0  42.8  0.40   3.14
2-5m      16    56  796.0  49.8  0.55   2.19
5-10m     11    73  996.0  90.6  0.88   3.78
10-20m    13    38  195.0  15.0  0.03   1.32
20-30m     3    67  212.0  70.6  0.62  21.66
```

### by weekday
```
            n  win%    net$   avg$  avgR    PF
weekday                                       
Friday     10    80   672.0   67.2  0.81  3.80
Monday     12    67  1472.0  122.7  1.03  9.30
Thursday    9    56   -14.0   -1.5  0.08  0.97
Tuesday    15    47   221.0   14.7  0.06  1.35
Wednesday  17    53   704.0   41.4  0.39  2.42
```

### lead-up medians, winners (37) vs losers (26)
```
                        winners  losers
day_open_to_entry_pts      9.50    9.00
pre60_move_pts            11.50   13.00
dist_from_day_high_pts    10.25    8.88
dist_from_day_low_pts     17.75   10.62
wait_mins                  3.50    5.00
C                          0.47    0.48
risk_usd                 111.25   98.12
target_r                   4.00    4.00
heat_before_1R_ticks      25.00   90.00
```

### best 5 trades
- date=2026-08-03 | entry_et=09:40 | side=long | level= | kind= | entry=7565.0 | stop=7552.75 | target=7614.0 | risk_ticks=49.0 | target_ticks=196.0 | exit=target | exit_et=12:16 | mins_in_trade=156.2 | qty=2 | pnl=474.5 | partial_qty=1 | partial_pnl=231.0 | mae_ticks=16.0 | mfe_ticks=197.0 | heat_before_1R_ticks=16.0 | clean_entry=False | max_fav_by_close_ticks=291.0 | close_vs_entry_ticks=256.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=191.0 | better_entry_30m_ticks=16.0 | best_exit_before_stop_ticks=291.0 | best_exit_et=15:02 | exit_capture_pct=66 | next_level=4H 08-03 02:00 high | next_level_ticks=4.0 | trade=2026-08-03 09:40 long | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:40 | wait_mins=0.3 | C=0.6 | swing=7566.25 | S=12.25 | str_h1=-0.2 | str_h2=0.46 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.39 | str_k1=1.0 | str_k2=-0.84 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7614.0 | risk_usd=122.5 | target_r=4.0 | r_result=3.87 | mfe_r=4.02 | mae_r=0.33 | giveback_r=0.12 | day_open_to_entry_pts=18.75 | pre60_move_pts=7.0 | dist_from_day_high_pts=6.0 | dist_from_day_low_pts=22.25 | after60_move_pts=4.5 | target_hit_after_exit=
- date=2026-05-05 | entry_et=09:43 | side=long | level= | kind= | entry=7268.0 | stop=7259.75 | target=7301.0 | risk_ticks=33.0 | target_ticks=132.0 | exit=flatten | exit_et=15:15 | mins_in_trade=331.2 | qty=3 | pnl=450.5 | partial_qty=2 | partial_pnl=309.5 | mae_ticks=5.0 | mfe_ticks=126.0 | heat_before_1R_ticks=4.0 | clean_entry=True | max_fav_by_close_ticks=127.0 | close_vs_entry_ticks=75.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=121.33 | better_entry_30m_ticks=4.0 | best_exit_before_stop_ticks=127.0 | best_exit_et=15:25 | exit_capture_pct=96 | next_level=4H 05-04 10:00 high | next_level_ticks=12.0 | trade=2026-05-05 09:43 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:43 | wait_mins=8.8 | C=0.5 | swing=7269.0 | S=8.25 | str_h1=0.2 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.31 | str_k1=1.0 | str_k2=-1.0 | str_k3=-0.44 | tp_level= | tp_index= | exit_price=7296.5 | risk_usd=123.75 | target_r=4.0 | r_result=3.64 | mfe_r=3.82 | mae_r=0.15 | giveback_r=0.14 | day_open_to_entry_pts=0.5 | pre60_move_pts=8.25 | dist_from_day_high_pts=6.0 | dist_from_day_low_pts=3.75 | after60_move_pts=3.25 | target_hit_after_exit=
- date=2026-06-29 | entry_et=09:37 | side=long | level= | kind= | entry=7461.75 | stop=7454.75 | target=7489.75 | risk_ticks=28.0 | target_ticks=112.0 | exit=target | exit_et=09:53 | mins_in_trade=16.2 | qty=3 | pnl=400.5 | partial_qty=2 | partial_pnl=262.0 | mae_ticks=6.0 | mfe_ticks=113.0 | heat_before_1R_ticks=6.0 | clean_entry=False | max_fav_by_close_ticks=161.0 | close_vs_entry_ticks=123.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=108.0 | better_entry_30m_ticks=80.0 | best_exit_before_stop_ticks=113.0 | best_exit_et=09:53 | exit_capture_pct=96 | next_level=4H 06-29 02:00 high | next_level_ticks=8.0 | trade=2026-06-29 09:37 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:37 | wait_mins=2.2 | C=0.55 | swing=7469.25 | S=7.0 | str_h1=-0.2 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.78 | str_k1=1.0 | str_k2=-0.97 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7489.75 | risk_usd=105.0 | target_r=4.0 | r_result=3.81 | mfe_r=4.04 | mae_r=0.21 | giveback_r=0.18 | day_open_to_entry_pts=4.5 | pre60_move_pts=11.5 | dist_from_day_high_pts=17.25 | dist_from_day_low_pts=17.25 | after60_move_pts=-3.75 | target_hit_after_exit=
- date=2026-01-21 | entry_et=13:57 | side=long | level= | kind= | entry=6861.5 | stop=6842.0 | target=6939.5 | risk_ticks=78.0 | target_ticks=312.0 | exit=target | exit_et=14:48 | mins_in_trade=50.8 | qty=1 | pnl=388.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=25.0 | mfe_ticks=313.0 | heat_before_1R_ticks=25.0 | clean_entry=False | max_fav_by_close_ticks=335.0 | close_vs_entry_ticks=196.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=312.0 | better_entry_30m_ticks=25.0 | best_exit_before_stop_ticks=335.0 | best_exit_et=15:00 | exit_capture_pct=93 | next_level=4H 01-19 22:00 low | next_level_ticks=69.0 | trade=2026-01-21 13:57 long | trigger_et=13:50 | limit_placed_et=13:50 | fill_et=13:57 | wait_mins=7.3 | C=0.53 | swing=6866.25 | S=19.5 | str_h1=-0.2 | str_h2=0.46 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.46 | str_k1=1.0 | str_k2=-0.13 | str_k3=-0.29 | tp_level= | tp_index= | exit_price=6939.5 | risk_usd=97.5 | target_r=4.0 | r_result=3.98 | mfe_r=4.01 | mae_r=0.32 | giveback_r=0.01 | day_open_to_entry_pts=8.75 | pre60_move_pts=17.75 | dist_from_day_high_pts=47.25 | dist_from_day_low_pts=24.25 | after60_move_pts=5.75 | target_hit_after_exit=
- date=2026-10-30 | entry_et=09:39 | side=short | level= | kind= | entry=7662.25 | stop=7678.25 | target=7598.25 | risk_ticks=64.0 | target_ticks=256.0 | exit=target | exit_et=13:50 | mins_in_trade=251.6 | qty=1 | pnl=318.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=30.0 | mfe_ticks=257.0 | heat_before_1R_ticks=30.0 | clean_entry=False | max_fav_by_close_ticks=416.0 | close_vs_entry_ticks=190.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=256.0 | better_entry_30m_ticks=30.0 | best_exit_before_stop_ticks=416.0 | best_exit_et=14:52 | exit_capture_pct=62 | next_level= | next_level_ticks= | trade=2026-10-30 09:39 short | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:39 | wait_mins=4.1 | C=0.61 | swing=7664.0 | S=16.0 | str_h1=0.6 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.87 | str_k1=1.0 | str_k2=-0.97 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7598.25 | risk_usd=80.0 | target_r=4.0 | r_result=3.98 | mfe_r=4.02 | mae_r=0.47 | giveback_r=0.02 | day_open_to_entry_pts=7.25 | pre60_move_pts=18.0 | dist_from_day_high_pts=7.75 | dist_from_day_low_pts=12.5 | after60_move_pts=38.25 | target_hit_after_exit=

### worst 5 trades
- date=2026-02-10 | entry_et=10:00 | side=long | level= | kind= | entry=6997.5 | stop=6970.0 | target=7107.5 | risk_ticks=110.0 | target_ticks=440.0 | exit=stop | exit_et=13:52 | mins_in_trade=232.0 | qty=1 | pnl=-140.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=110.0 | mfe_ticks=36.0 | heat_before_1R_ticks=140.0 | clean_entry=False | max_fav_by_close_ticks=36.0 | close_vs_entry_ticks=-134.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-111.0 | better_entry_30m_ticks=41.0 | best_exit_before_stop_ticks=36.0 | best_exit_et=10:31 | exit_capture_pct=-308 | next_level=4H 02-09 14:00 high | next_level_ticks=12.0 | trade=2026-02-10 10:00 long | trigger_et=10:00 | limit_placed_et=10:00 | fill_et=10:00 | wait_mins=0.0 | C=0.62 | swing=6996.5 | S=27.5 | str_h1=-0.2 | str_h2=0.25 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.41 | str_k1=1.0 | str_k2=-0.75 | str_k3=-0.46 | tp_level= | tp_index= | exit_price=6969.75 | risk_usd=137.5 | target_r=4.0 | r_result=-1.02 | mfe_r=0.33 | mae_r=1.0 | giveback_r=1.34 | day_open_to_entry_pts=7.75 | pre60_move_pts=13.0 | dist_from_day_high_pts=4.75 | dist_from_day_low_pts=22.5 | after60_move_pts=12.5 | target_hit_after_exit=False
- date=2026-10-15 | entry_et=10:00 | side=short | level= | kind= | entry=7728.5 | stop=7756.0 | target=7618.5 | risk_ticks=110.0 | target_ticks=440.0 | exit=stop | exit_et=10:38 | mins_in_trade=38.8 | qty=1 | pnl=-140.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=112.0 | mfe_ticks=4.0 | heat_before_1R_ticks=293.0 | clean_entry=False | max_fav_by_close_ticks=4.0 | close_vs_entry_ticks=-259.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-111.0 | better_entry_30m_ticks=99.0 | best_exit_before_stop_ticks=4.0 | best_exit_et=10:00 | exit_capture_pct=-2775 | next_level=4H 10-15 06:00 low | next_level_ticks=45.0 | trade=2026-10-15 10:00 short | trigger_et=09:55 | limit_placed_et=09:55 | fill_et=10:00 | wait_mins=5.1 | C=0.61 | swing=7728.75 | S=27.5 | str_h1=0.2 | str_h2=0.74 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.31 | str_k1=1.0 | str_k2=-0.99 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7756.25 | risk_usd=137.5 | target_r=4.0 | r_result=-1.02 | mfe_r=0.04 | mae_r=1.02 | giveback_r=1.05 | day_open_to_entry_pts=7.25 | pre60_move_pts=26.25 | dist_from_day_high_pts=19.25 | dist_from_day_low_pts=11.25 | after60_move_pts=3.25 | target_hit_after_exit=False
- date=2026-03-13 | entry_et=09:50 | side=long | level= | kind= | entry=6724.5 | stop=6697.25 | target=6833.5 | risk_ticks=109.0 | target_ticks=436.0 | exit=stop | exit_et=10:17 | mins_in_trade=27.3 | qty=1 | pnl=-139.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=109.0 | mfe_ticks=33.0 | heat_before_1R_ticks=390.0 | clean_entry=False | max_fav_by_close_ticks=33.0 | close_vs_entry_ticks=-362.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-110.0 | better_entry_30m_ticks=133.0 | best_exit_before_stop_ticks=33.0 | best_exit_et=09:54 | exit_capture_pct=-333 | next_level=4H 03-12 10:00 high | next_level_ticks=19.0 | trade=2026-03-13 09:50 long | trigger_et=09:45 | limit_placed_et=09:45 | fill_et=09:50 | wait_mins=5.0 | C=0.49 | swing=6725.25 | S=27.25 | str_h1=-0.6 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.39 | str_k1=1.0 | str_k2=-0.99 | str_k3=-0.15 | tp_level= | tp_index= | exit_price=6697.0 | risk_usd=136.25 | target_r=4.0 | r_result=-1.02 | mfe_r=0.3 | mae_r=1.0 | giveback_r=1.31 | day_open_to_entry_pts=18.0 | pre60_move_pts=10.75 | dist_from_day_high_pts=13.0 | dist_from_day_low_pts=21.25 | after60_move_pts=19.5 | target_hit_after_exit=False
- date=2026-04-16 | entry_et=10:06 | side=short | level= | kind= | entry=7058.0 | stop=7071.25 | target=7013.75 | risk_ticks=53.0 | target_ticks=177.0 | exit=stop | exit_et=11:09 | mins_in_trade=62.6 | qty=2 | pnl=-138.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=53.0 | mfe_ticks=41.0 | heat_before_1R_ticks=124.0 | clean_entry=False | max_fav_by_close_ticks=41.0 | close_vs_entry_ticks=-80.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-54.0 | better_entry_30m_ticks=18.0 | best_exit_before_stop_ticks=41.0 | best_exit_et=10:23 | exit_capture_pct=-132 | next_level=4H 04-15 18:00 low | next_level_ticks=10.0 | trade=2026-04-16 10:06 short | trigger_et=09:55 | limit_placed_et=09:55 | fill_et=10:06 | wait_mins=11.7 | C=0.58 | swing=7059.0 | S=13.25 | str_h1=-0.6 | str_h2=-0.38 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.58 | str_k1=1.0 | str_k2=-0.98 | str_k3=-0.36 | tp_level=7013.75 | tp_index=1.0 | exit_price=7071.5 | risk_usd=132.5 | target_r=3.34 | r_result=-1.04 | mfe_r=0.77 | mae_r=1.0 | giveback_r=1.79 | day_open_to_entry_pts=13.5 | pre60_move_pts=21.0 | dist_from_day_high_pts=16.0 | dist_from_day_low_pts=11.5 | after60_move_pts=4.0 | target_hit_after_exit=False
- date=2026-09-22 | entry_et=09:40 | side=long | level= | kind= | entry=7841.5 | stop=7833.5 | target=7873.5 | risk_ticks=32.0 | target_ticks=128.0 | exit=stop | exit_et=09:56 | mins_in_trade=16.2 | qty=3 | pnl=-128.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=32.0 | mfe_ticks=16.0 | heat_before_1R_ticks=77.0 | clean_entry=False | max_fav_by_close_ticks=21.0 | close_vs_entry_ticks=-5.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-33.0 | better_entry_30m_ticks=33.0 | best_exit_before_stop_ticks=16.0 | best_exit_et=09:41 | exit_capture_pct=-206 | next_level=4H 09-22 02:00 high | next_level_ticks=6.0 | trade=2026-09-22 09:40 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:40 | wait_mins=5.6 | C=0.71 | swing=7842.75 | S=8.0 | str_h1=-0.2 | str_h2=0.08 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=1.0 | str_k1=1.0 | str_k2=-0.88 | str_k3=-0.4 | tp_level= | tp_index= | exit_price=7833.25 | risk_usd=120.0 | target_r=4.0 | r_result=-1.07 | mfe_r=0.5 | mae_r=1.0 | giveback_r=1.53 | day_open_to_entry_pts=4.5 | pre60_move_pts=5.25 | dist_from_day_high_pts=7.0 | dist_from_day_low_pts=6.0 | after60_move_pts=12.5 | target_hit_after_exit=False

## Discrepancy audit

```
pnl_mismatch                       v6_fused__own    0
limit_fill_not_at_limit            v6_fused__own    0
stop_slippage_exceeded             v6_fused__own    0
loss_over_cap                      v6_fused__own    0
target_closer_than_min_r           v6_fused__own    0
trigger_outside_killzone           v6_fused__own    0
fill_outside_killzone              v6_fused__own    2
entry_at_or_after_flatten          v6_fused__own    0
flatten_exit_off_time              v6_fused__own    0
over_max_trades_per_day            v6_fused__own    0
after_daily_loss_limit             v6_fused__own    0
c_gate_violated                    v6_fused__own    0
entry_without_exit                 v6_fused__own    0
exit_without_entry                 v6_fused__own    0
overlapping_positions              v6_fused__own    0
qty_not_risk_sized                 v6_fused__own    0
signal_side_mismatch               v6_fused__own    0
cross_model_plan_differs           all              0
```
