# Trade analysis

## v7_guard__own

82 trades, net $3,728, win 50%, PF 2.19, avg R 0.46

### by exit
```
          n  win%    net$   avg$  avgR    PF
exit                                        
flatten  48    65  2784.0   58.0  0.55  6.41
stop     25     4 -2341.0  -93.6 -0.91  0.11
target    9   100  3285.0  365.0  3.72   inf
```

### by hour
```
       n  win%    net$  avg$  avgR    PF
hour                                    
09    28    46  1951.0  69.7  0.72  2.31
10    27    63  1331.0  49.3  0.45  2.27
11     2     0  -157.0 -78.4 -0.90  0.00
13     3    33   247.0  82.2  0.91  2.74
14    20    45   353.0  17.6  0.20  2.20
15     2    50     3.0   1.6  0.02  1.42
```

### by side
```
        n  win%    net$  avg$  avgR    PF
side                                     
long   45    53  2685.0  59.7  0.55  2.62
short  37    46  1043.0  28.2  0.34  1.70
```

### by C_tercile
```
            n  win%    net$  avg$  avgR    PF
C_tercile                                    
low        28    39   687.0  24.5  0.28  1.55
mid        27    56   894.0  33.1  0.33  2.00
high       27    56  2148.0  79.5  0.77  3.18
```

### by with_day_move
```
                n  win%    net$  avg$  avgR    PF
with_day_move                                    
False           8    12  -220.0 -27.5 -0.24  0.32
True           74    54  3948.0  53.4  0.53  2.40
```

### by wait_bin
```
           n  win%    net$   avg$  avgR     PF
wait_bin                                      
<=2m      24    50   847.0   35.3  0.39   2.17
2-5m      19    53  1055.0   55.5  0.61   2.50
5-10m     16    50   684.0   42.8  0.40   1.85
10-20m    18    39   435.0   24.2  0.19   1.48
20-30m     5    80   706.0  141.2  1.30  69.88
```

### by weekday
```
            n  win%    net$   avg$  avgR    PF
weekday                                       
Friday     14    50   622.0   44.4  0.56  2.31
Monday     16    62  1887.0  118.0  0.97  5.92
Thursday   14    50     5.0    0.4  0.18  1.01
Tuesday    21    43   660.0   31.4  0.28  1.75
Wednesday  17    47   554.0   32.6  0.33  1.90
```

### lead-up medians, winners (41) vs losers (41)
```
                        winners  losers
day_open_to_entry_pts      8.50    6.75
pre60_move_pts            11.50   12.25
dist_from_day_high_pts    12.75    8.75
dist_from_day_low_pts     13.75   11.50
wait_mins                  4.50    5.00
C                          0.40    0.39
risk_usd                 105.00   98.75
target_r                   4.00    4.00
heat_before_1R_ticks      20.00   68.00
```

### best 5 trades
- date=2026-08-03 | entry_et=09:40 | side=long | level= | kind= | entry=7565.0 | stop=7552.75 | target=7614.0 | risk_ticks=49.0 | target_ticks=196.0 | exit=target | exit_et=12:16 | mins_in_trade=156.2 | qty=2 | pnl=474.5 | partial_qty=1 | partial_pnl=231.0 | mae_ticks=16.0 | mfe_ticks=197.0 | heat_before_1R_ticks=16.0 | clean_entry=False | max_fav_by_close_ticks=291.0 | close_vs_entry_ticks=256.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=191.0 | better_entry_30m_ticks=16.0 | best_exit_before_stop_ticks=291.0 | best_exit_et=15:02 | exit_capture_pct=66.0 | next_level=4H 08-03 02:00 high | next_level_ticks=4.0 | trade=2026-08-03 09:40 long | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:40 | wait_mins=0.3 | C=0.49 | swing=7566.25 | S=12.25 | str_h1=-0.2 | str_h2=0.46 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.39 | str_k1=1.0 | str_k2=-0.84 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7614.0 | risk_usd=122.5 | target_r=4.0 | r_result=3.87 | mfe_r=4.02 | mae_r=0.33 | giveback_r=0.12 | day_open_to_entry_pts=18.75 | pre60_move_pts=7.0 | dist_from_day_high_pts=6.0 | dist_from_day_low_pts=22.25 | after60_move_pts=4.5 | target_hit_after_exit=
- date=2026-05-05 | entry_et=09:43 | side=long | level= | kind= | entry=7268.0 | stop=7259.75 | target=7301.0 | risk_ticks=33.0 | target_ticks=132.0 | exit=flatten | exit_et=15:15 | mins_in_trade=331.2 | qty=3 | pnl=450.5 | partial_qty=2 | partial_pnl=309.5 | mae_ticks=5.0 | mfe_ticks=126.0 | heat_before_1R_ticks=4.0 | clean_entry=True | max_fav_by_close_ticks=127.0 | close_vs_entry_ticks=75.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=121.33 | better_entry_30m_ticks=4.0 | best_exit_before_stop_ticks=127.0 | best_exit_et=15:25 | exit_capture_pct=96.0 | next_level=4H 05-04 10:00 high | next_level_ticks=12.0 | trade=2026-05-05 09:43 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:43 | wait_mins=8.8 | C=0.47 | swing=7269.0 | S=8.25 | str_h1=0.2 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.31 | str_k1=1.0 | str_k2=-1.0 | str_k3=-0.44 | tp_level= | tp_index= | exit_price=7296.5 | risk_usd=123.75 | target_r=4.0 | r_result=3.64 | mfe_r=3.82 | mae_r=0.15 | giveback_r=0.14 | day_open_to_entry_pts=0.5 | pre60_move_pts=8.25 | dist_from_day_high_pts=6.0 | dist_from_day_low_pts=3.75 | after60_move_pts=3.25 | target_hit_after_exit=
- date=2026-09-21 | entry_et=10:05 | side=long | level= | kind= | entry=7770.25 | stop=7762.5 | target=7801.25 | risk_ticks=31.0 | target_ticks=124.0 | exit=target | exit_et=11:38 | mins_in_trade=92.8 | qty=3 | pnl=443.0 | partial_qty=2 | partial_pnl=289.5 | mae_ticks=10.0 | mfe_ticks=125.0 | heat_before_1R_ticks=10.0 | clean_entry=False | max_fav_by_close_ticks=308.0 | close_vs_entry_ticks=259.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=119.33 | better_entry_30m_ticks=10.0 | best_exit_before_stop_ticks=308.0 | best_exit_et=15:39 | exit_capture_pct=39.0 | next_level=4H 09-21 06:00 high | next_level_ticks=19.0 | trade=2026-09-21 10:05 long | trigger_et=09:55 | limit_placed_et=09:55 | fill_et=10:05 | wait_mins=10.4 | C=0.3 | swing=7771.25 | S=7.75 | str_h1=-0.2 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.65 | str_k1=0.0 | str_k2=-0.98 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7801.25 | risk_usd=116.25 | target_r=4.0 | r_result=3.81 | mfe_r=4.03 | mae_r=0.32 | giveback_r=0.18 | day_open_to_entry_pts=9.75 | pre60_move_pts=11.0 | dist_from_day_high_pts=5.75 | dist_from_day_low_pts=12.0 | after60_move_pts=23.5 | target_hit_after_exit=
- date=2026-06-29 | entry_et=09:37 | side=long | level= | kind= | entry=7461.75 | stop=7454.75 | target=7489.75 | risk_ticks=28.0 | target_ticks=112.0 | exit=target | exit_et=09:53 | mins_in_trade=16.2 | qty=3 | pnl=400.5 | partial_qty=2 | partial_pnl=262.0 | mae_ticks=6.0 | mfe_ticks=113.0 | heat_before_1R_ticks=6.0 | clean_entry=False | max_fav_by_close_ticks=161.0 | close_vs_entry_ticks=123.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=108.0 | better_entry_30m_ticks=80.0 | best_exit_before_stop_ticks=113.0 | best_exit_et=09:53 | exit_capture_pct=96.0 | next_level=4H 06-29 02:00 high | next_level_ticks=8.0 | trade=2026-06-29 09:37 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:37 | wait_mins=2.2 | C=0.48 | swing=7469.25 | S=7.0 | str_h1=-0.2 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.78 | str_k1=1.0 | str_k2=-0.97 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7489.75 | risk_usd=105.0 | target_r=4.0 | r_result=3.81 | mfe_r=4.04 | mae_r=0.21 | giveback_r=0.18 | day_open_to_entry_pts=4.5 | pre60_move_pts=11.5 | dist_from_day_high_pts=17.25 | dist_from_day_low_pts=17.25 | after60_move_pts=-3.75 | target_hit_after_exit=
- date=2026-08-11 | entry_et=10:00 | side=short | level= | kind= | entry=7785.5 | stop=7795.75 | target=7744.5 | risk_ticks=41.0 | target_ticks=164.0 | exit=target | exit_et=14:28 | mins_in_trade=268.1 | qty=2 | pnl=395.75 | partial_qty=1 | partial_pnl=192.25 | mae_ticks=6.0 | mfe_ticks=165.0 | heat_before_1R_ticks=6.0 | clean_entry=False | max_fav_by_close_ticks=190.0 | close_vs_entry_ticks=144.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=159.5 | better_entry_30m_ticks=6.0 | best_exit_before_stop_ticks=190.0 | best_exit_et=14:29 | exit_capture_pct=84.0 | next_level=4H 08-11 02:00 high | next_level_ticks=4.0 | trade=2026-08-11 10:00 short | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=10:00 | wait_mins=25.9 | C=0.3 | swing=7785.25 | S=10.25 | str_h1=-0.2 | str_h2=-0.82 | str_h3=0.02 | str_l1=0.5 | str_l2=1.0 | str_l3=0.36 | str_k1=1.0 | str_k2=-0.03 | str_k3=-0.39 | tp_level= | tp_index= | exit_price=7744.5 | risk_usd=102.5 | target_r=4.0 | r_result=3.86 | mfe_r=4.02 | mae_r=0.15 | giveback_r=0.13 | day_open_to_entry_pts=6.25 | pre60_move_pts=8.5 | dist_from_day_high_pts=7.0 | dist_from_day_low_pts=13.75 | after60_move_pts=6.5 | target_hit_after_exit=

### worst 5 trades
- date=2025-12-11 | entry_et=10:09 | side=short | level= | kind= | entry=6863.5 | stop=6877.5 | target=6817.5 | risk_ticks=56.0 | target_ticks=184.0 | exit=stop | exit_et=10:22 | mins_in_trade=12.4 | qty=2 | pnl=-145.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=56.0 | mfe_ticks=22.0 | heat_before_1R_ticks=183.0 | clean_entry=False | max_fav_by_close_ticks=25.0 | close_vs_entry_ticks=-158.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-57.0 | better_entry_30m_ticks=85.0 | best_exit_before_stop_ticks=22.0 | best_exit_et=10:11 | exit_capture_pct=-259.0 | next_level=4H 12-10 10:00 high | next_level_ticks=14.0 | trade=2025-12-11 10:09 short | trigger_et=09:50 | limit_placed_et=09:50 | fill_et=10:09 | wait_mins=19.7 | C=0.43 | swing=6862.5 | S=14.0 | str_h1=0.0 | str_h2=0.62 | str_h3=0.02 | str_l1=0.5 | str_l2=1.0 | str_l3=0.36 | str_k1=1.0 | str_k2=-0.04 | str_k3=-0.47 | tp_level=6817.5 | tp_index=0.0 | exit_price=6877.75 | risk_usd=140.0 | target_r=3.29 | r_result=-1.04 | mfe_r=0.39 | mae_r=1.0 | giveback_r=1.41 | day_open_to_entry_pts=4.5 | pre60_move_pts=13.75 | dist_from_day_high_pts=11.75 | dist_from_day_low_pts=25.5 | after60_move_pts=20.5 | target_hit_after_exit=False
- date=2025-12-11 | entry_et=10:35 | side=long | level= | kind= | entry=6876.0 | stop=6862.0 | target=6932.0 | risk_ticks=56.0 | target_ticks=224.0 | exit=stop | exit_et=10:50 | mins_in_trade=15.8 | qty=2 | pnl=-145.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=56.0 | mfe_ticks=14.0 | heat_before_1R_ticks=75.0 | clean_entry=False | max_fav_by_close_ticks=133.0 | close_vs_entry_ticks=108.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-57.0 | better_entry_30m_ticks=75.0 | best_exit_before_stop_ticks=14.0 | best_exit_et=10:39 | exit_capture_pct=-407.0 | next_level=4H 12-11 06:00 high | next_level_ticks=4.0 | trade=2025-12-11 10:35 long | trigger_et=10:25 | limit_placed_et=10:25 | fill_et=10:35 | wait_mins=10.0 | C=0.34 | swing=6875.25 | S=14.0 | str_h1=0.0 | str_h2=-0.62 | str_h3=0.37 | str_l1=0.5 | str_l2=1.0 | str_l3=0.34 | str_k1=1.0 | str_k2=-0.74 | str_k3=-0.25 | tp_level= | tp_index= | exit_price=6861.75 | risk_usd=140.0 | target_r=4.0 | r_result=-1.04 | mfe_r=0.25 | mae_r=1.0 | giveback_r=1.27 | day_open_to_entry_pts=8.0 | pre60_move_pts=11.0 | dist_from_day_high_pts=8.75 | dist_from_day_low_pts=38.0 | after60_move_pts=24.75 | target_hit_after_exit=False
- date=2026-04-16 | entry_et=10:06 | side=short | level= | kind= | entry=7058.0 | stop=7071.25 | target=7017.25 | risk_ticks=53.0 | target_ticks=163.0 | exit=stop | exit_et=11:09 | mins_in_trade=62.6 | qty=2 | pnl=-138.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=53.0 | mfe_ticks=41.0 | heat_before_1R_ticks=124.0 | clean_entry=False | max_fav_by_close_ticks=41.0 | close_vs_entry_ticks=-80.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-54.0 | better_entry_30m_ticks=18.0 | best_exit_before_stop_ticks=41.0 | best_exit_et=10:23 | exit_capture_pct=-132.0 | next_level=4H 04-15 18:00 low | next_level_ticks=10.0 | trade=2026-04-16 10:06 short | trigger_et=09:55 | limit_placed_et=09:55 | fill_et=10:06 | wait_mins=11.7 | C=0.44 | swing=7059.0 | S=13.25 | str_h1=-0.6 | str_h2=-0.38 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.58 | str_k1=1.0 | str_k2=-0.98 | str_k3=-0.36 | tp_level=7017.25 | tp_index=0.0 | exit_price=7071.5 | risk_usd=132.5 | target_r=3.08 | r_result=-1.04 | mfe_r=0.77 | mae_r=1.0 | giveback_r=1.79 | day_open_to_entry_pts=13.5 | pre60_move_pts=21.0 | dist_from_day_high_pts=16.0 | dist_from_day_low_pts=11.5 | after60_move_pts=4.0 | target_hit_after_exit=False
- date=2026-07-09 | entry_et=09:40 | side=long | level= | kind= | entry=7551.0 | stop=7542.75 | target=7584.0 | risk_ticks=33.0 | target_ticks=132.0 | exit=stop | exit_et=10:15 | mins_in_trade=35.2 | qty=3 | pnl=-132.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=34.0 | mfe_ticks=62.0 | heat_before_1R_ticks=10.0 | clean_entry=False | max_fav_by_close_ticks=176.0 | close_vs_entry_ticks=127.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=True | with_day_move=True | exit_ticks=-34.0 | better_entry_30m_ticks=10.0 | best_exit_before_stop_ticks=62.0 | best_exit_et=09:56 | exit_capture_pct=-55.0 | next_level=4H 07-08 22:00 high | next_level_ticks=12.0 | trade=2026-07-09 09:40 long | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:40 | wait_mins=0.1 | C=0.36 | swing=7554.5 | S=8.25 | str_h1=0.0 | str_h2=0.6 | str_h3=0.43 | str_l1=0.5 | str_l2=1.0 | str_l3=-0.22 | str_k1=1.0 | str_k2=-0.86 | str_k3=-0.38 | tp_level= | tp_index= | exit_price=7542.5 | risk_usd=123.75 | target_r=4.0 | r_result=-1.07 | mfe_r=1.88 | mae_r=1.03 | giveback_r=2.91 | day_open_to_entry_pts=4.25 | pre60_move_pts=3.25 | dist_from_day_high_pts=6.25 | dist_from_day_low_pts=20.75 | after60_move_pts=28.25 | target_hit_after_exit=True
- date=2026-09-22 | entry_et=09:40 | side=long | level= | kind= | entry=7841.5 | stop=7833.5 | target=7873.5 | risk_ticks=32.0 | target_ticks=128.0 | exit=stop | exit_et=09:56 | mins_in_trade=16.2 | qty=3 | pnl=-128.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=32.0 | mfe_ticks=16.0 | heat_before_1R_ticks=77.0 | clean_entry=False | max_fav_by_close_ticks=21.0 | close_vs_entry_ticks=-5.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-33.0 | better_entry_30m_ticks=33.0 | best_exit_before_stop_ticks=16.0 | best_exit_et=09:41 | exit_capture_pct=-206.0 | next_level=4H 09-22 02:00 high | next_level_ticks=6.0 | trade=2026-09-22 09:40 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:40 | wait_mins=5.6 | C=0.57 | swing=7842.75 | S=8.0 | str_h1=-0.2 | str_h2=0.08 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=1.0 | str_k1=1.0 | str_k2=-0.88 | str_k3=-0.4 | tp_level= | tp_index= | exit_price=7833.25 | risk_usd=120.0 | target_r=4.0 | r_result=-1.07 | mfe_r=0.5 | mae_r=1.0 | giveback_r=1.53 | day_open_to_entry_pts=4.5 | pre60_move_pts=5.25 | dist_from_day_high_pts=7.0 | dist_from_day_low_pts=6.0 | after60_move_pts=12.5 | target_hit_after_exit=False

## v7_guard_run8__own

80 trades, net $4,015, win 50%, PF 2.29, avg R 0.51

### by exit
```
          n  win%    net$   avg$  avgR    PF
exit                                        
flatten  48    69  4332.0   90.2  0.87  9.88
stop     31    19 -1210.0  -39.0 -0.28  0.54
target    1   100   893.0  893.0  7.68   inf
```

### by hour
```
       n  win%    net$  avg$  avgR    PF
hour                                    
09    28    46  2170.0  77.5  0.81  2.46
10    27    59  1428.0  52.9  0.49  2.36
11     2     0  -157.0 -78.4 -0.90  0.00
13     3    33   190.0  63.5  0.72  2.34
14    19    47   372.0  19.6  0.22  2.35
15     1   100    11.0  11.0  0.10   inf
```

### by side
```
        n  win%    net$  avg$  avgR    PF
side                                     
long   44    52  2714.0  61.7  0.56  2.65
short  36    47  1300.0  36.1  0.44  1.88
```

### by C_tercile
```
            n  win%    net$  avg$  avgR    PF
C_tercile                                    
low        27    41  1271.0  47.1  0.49  2.02
mid        26    58   876.0  33.7  0.36  2.00
high       27    52  1868.0  69.2  0.67  2.89
```

### by with_day_move
```
                n  win%    net$  avg$  avgR    PF
with_day_move                                    
False           8    12  -220.0 -27.5 -0.24  0.32
True           72    54  4235.0  58.8  0.59  2.52
```

### by wait_bin
```
           n  win%    net$   avg$  avgR     PF
wait_bin                                      
<=2m      22    55  1190.0   54.1  0.58   2.70
2-5m      19    53   985.0   51.9  0.59   2.40
5-10m     16    50   600.0   37.5  0.35   1.75
10-20m    18    33   556.0   30.9  0.26   1.62
20-30m     5    80   682.0  136.4  1.25  67.56
```

### by weekday
```
            n  win%    net$   avg$  avgR    PF
weekday                                       
Friday     14    50   806.0   57.6  0.71  2.70
Monday     15    67  2214.0  147.6  1.21  6.90
Thursday   14    50   121.0    8.7  0.28  1.15
Tuesday    20    40   414.0   20.7  0.19  1.48
Wednesday  17    47   460.0   27.1  0.27  1.75
```

### lead-up medians, winners (40) vs losers (40)
```
                        winners  losers
day_open_to_entry_pts      8.62    6.62
pre60_move_pts            11.50   12.25
dist_from_day_high_pts    13.25    8.75
dist_from_day_low_pts     14.25   11.75
wait_mins                  4.30    5.30
C                          0.40    0.40
risk_usd                 105.00  100.00
target_r                   8.00    8.00
heat_before_1R_ticks      20.50   68.50
```

### best 5 trades
- date=2026-09-21 | entry_et=10:05 | side=long | level= | kind= | entry=7770.25 | stop=7762.5 | target=7832.25 | risk_ticks=31.0 | target_ticks=248.0 | exit=target | exit_et=14:14 | mins_in_trade=249.2 | qty=3 | pnl=893.0 | partial_qty=2 | partial_pnl=584.5 | mae_ticks=10.0 | mfe_ticks=249.0 | heat_before_1R_ticks=10.0 | clean_entry=False | max_fav_by_close_ticks=308.0 | close_vs_entry_ticks=259.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=239.33 | better_entry_30m_ticks=10.0 | best_exit_before_stop_ticks=308.0 | best_exit_et=15:39 | exit_capture_pct=78.0 | next_level=4H 09-21 06:00 high | next_level_ticks=19.0 | trade=2026-09-21 10:05 long | trigger_et=09:55 | limit_placed_et=09:55 | fill_et=10:05 | wait_mins=10.4 | C=0.3 | swing=7771.25 | S=7.75 | str_h1=-0.2 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.65 | str_k1=0.0 | str_k2=-0.98 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7832.25 | risk_usd=116.25 | target_r=8.0 | r_result=7.68 | mfe_r=8.03 | mae_r=0.32 | giveback_r=0.31 | day_open_to_entry_pts=9.75 | pre60_move_pts=11.0 | dist_from_day_high_pts=5.75 | dist_from_day_low_pts=12.0 | after60_move_pts=12.5 | target_hit_after_exit=
- date=2026-08-03 | entry_et=09:40 | side=long | level= | kind= | entry=7565.0 | stop=7552.75 | target=7663.0 | risk_ticks=49.0 | target_ticks=392.0 | exit=flatten | exit_et=15:15 | mins_in_trade=334.7 | qty=2 | pnl=679.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=16.0 | mfe_ticks=291.0 | heat_before_1R_ticks=16.0 | clean_entry=False | max_fav_by_close_ticks=291.0 | close_vs_entry_ticks=256.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=273.0 | better_entry_30m_ticks=16.0 | best_exit_before_stop_ticks=291.0 | best_exit_et=15:02 | exit_capture_pct=94.0 | next_level=4H 08-03 02:00 high | next_level_ticks=4.0 | trade=2026-08-03 09:40 long | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:40 | wait_mins=0.3 | C=0.49 | swing=7566.25 | S=12.25 | str_h1=-0.2 | str_h2=0.46 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.39 | str_k1=1.0 | str_k2=-0.84 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7633.25 | risk_usd=122.5 | target_r=8.0 | r_result=5.55 | mfe_r=5.94 | mae_r=0.33 | giveback_r=0.37 | day_open_to_entry_pts=18.75 | pre60_move_pts=7.0 | dist_from_day_high_pts=6.0 | dist_from_day_low_pts=22.25 | after60_move_pts=4.0 | target_hit_after_exit=
- date=2026-10-16 | entry_et=09:44 | side=short | level= | kind= | entry=7789.5 | stop=7807.75 | target=7643.5 | risk_ticks=73.0 | target_ticks=584.0 | exit=flatten | exit_et=15:15 | mins_in_trade=330.3 | qty=1 | pnl=443.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=28.0 | mfe_ticks=454.0 | heat_before_1R_ticks=28.0 | clean_entry=False | max_fav_by_close_ticks=454.0 | close_vs_entry_ticks=355.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=356.0 | better_entry_30m_ticks=18.0 | best_exit_before_stop_ticks=454.0 | best_exit_et=15:07 | exit_capture_pct=78.0 | next_level=4H 10-15 22:00 low | next_level_ticks=9.0 | trade=2026-10-16 09:44 short | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:44 | wait_mins=4.7 | C=0.32 | swing=7792.5 | S=18.25 | str_h1=-0.6 | str_h2=-0.28 | str_h3=0.15 | str_l1=0.5 | str_l2=1.0 | str_l3=0.34 | str_k1=1.0 | str_k2=-0.29 | str_k3=-0.2 | tp_level= | tp_index= | exit_price=7700.5 | risk_usd=91.25 | target_r=8.0 | r_result=4.86 | mfe_r=6.22 | mae_r=0.38 | giveback_r=1.34 | day_open_to_entry_pts=13.25 | pre60_move_pts=14.5 | dist_from_day_high_pts=13.75 | dist_from_day_low_pts=9.0 | after60_move_pts=12.25 | target_hit_after_exit=
- date=2026-02-12 | entry_et=09:51 | side=short | level= | kind= | entry=6976.5 | stop=6992.0 | target=6852.5 | risk_ticks=62.0 | target_ticks=496.0 | exit=stop | exit_et=13:54 | mins_in_trade=242.8 | qty=1 | pnl=424.75 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=10.0 | mfe_ticks=466.0 | heat_before_1R_ticks=10.0 | clean_entry=False | max_fav_by_close_ticks=538.0 | close_vs_entry_ticks=484.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=True | with_day_move=True | exit_ticks=341.0 | better_entry_30m_ticks=10.0 | best_exit_before_stop_ticks=538.0 | best_exit_et=15:51 | exit_capture_pct=63.0 | next_level=4H 02-12 02:00 low | next_level_ticks=7.0 | trade=2026-02-12 09:51 short | trigger_et=09:50 | limit_placed_et=09:50 | fill_et=09:51 | wait_mins=1.4 | C=0.38 | swing=6973.5 | S=15.5 | str_h1=0.6 | str_h2=-0.57 | str_h3=-0.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.36 | str_k1=1.0 | str_k2=-0.02 | str_k3=-0.46 | tp_level= | tp_index= | exit_price=6891.25 | risk_usd=77.5 | target_r=8.0 | r_result=5.48 | mfe_r=7.52 | mae_r=0.16 | giveback_r=2.02 | day_open_to_entry_pts=5.0 | pre60_move_pts=12.5 | dist_from_day_high_pts=16.25 | dist_from_day_low_pts=7.0 | after60_move_pts=17.25 | target_hit_after_exit=False
- date=2026-05-05 | entry_et=09:43 | side=long | level= | kind= | entry=7268.0 | stop=7259.75 | target=7334.0 | risk_ticks=33.0 | target_ticks=264.0 | exit=flatten | exit_et=15:15 | mins_in_trade=331.2 | qty=3 | pnl=423.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=5.0 | mfe_ticks=126.0 | heat_before_1R_ticks=4.0 | clean_entry=True | max_fav_by_close_ticks=127.0 | close_vs_entry_ticks=75.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=114.0 | better_entry_30m_ticks=4.0 | best_exit_before_stop_ticks=127.0 | best_exit_et=15:25 | exit_capture_pct=90.0 | next_level=4H 05-04 10:00 high | next_level_ticks=12.0 | trade=2026-05-05 09:43 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:43 | wait_mins=8.8 | C=0.47 | swing=7269.0 | S=8.25 | str_h1=0.2 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.31 | str_k1=1.0 | str_k2=-1.0 | str_k3=-0.44 | tp_level= | tp_index= | exit_price=7296.5 | risk_usd=123.75 | target_r=8.0 | r_result=3.42 | mfe_r=3.82 | mae_r=0.15 | giveback_r=0.36 | day_open_to_entry_pts=0.5 | pre60_move_pts=8.25 | dist_from_day_high_pts=6.0 | dist_from_day_low_pts=3.75 | after60_move_pts=3.25 | target_hit_after_exit=

### worst 5 trades
- date=2025-12-11 | entry_et=10:09 | side=short | level= | kind= | entry=6863.5 | stop=6877.5 | target=6751.5 | risk_ticks=56.0 | target_ticks=448.0 | exit=stop | exit_et=10:22 | mins_in_trade=12.4 | qty=2 | pnl=-145.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=56.0 | mfe_ticks=22.0 | heat_before_1R_ticks=183.0 | clean_entry=False | max_fav_by_close_ticks=25.0 | close_vs_entry_ticks=-158.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-57.0 | better_entry_30m_ticks=85.0 | best_exit_before_stop_ticks=22.0 | best_exit_et=10:11 | exit_capture_pct=-259.0 | next_level=4H 12-10 10:00 high | next_level_ticks=14.0 | trade=2025-12-11 10:09 short | trigger_et=09:50 | limit_placed_et=09:50 | fill_et=10:09 | wait_mins=19.7 | C=0.43 | swing=6862.5 | S=14.0 | str_h1=0.0 | str_h2=0.62 | str_h3=0.02 | str_l1=0.5 | str_l2=1.0 | str_l3=0.36 | str_k1=1.0 | str_k2=-0.04 | str_k3=-0.47 | tp_level= | tp_index= | exit_price=6877.75 | risk_usd=140.0 | target_r=8.0 | r_result=-1.04 | mfe_r=0.39 | mae_r=1.0 | giveback_r=1.41 | day_open_to_entry_pts=4.5 | pre60_move_pts=13.75 | dist_from_day_high_pts=11.75 | dist_from_day_low_pts=25.5 | after60_move_pts=20.5 | target_hit_after_exit=False
- date=2025-12-11 | entry_et=10:35 | side=long | level= | kind= | entry=6876.0 | stop=6862.0 | target=6988.0 | risk_ticks=56.0 | target_ticks=448.0 | exit=stop | exit_et=10:50 | mins_in_trade=15.8 | qty=2 | pnl=-145.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=56.0 | mfe_ticks=14.0 | heat_before_1R_ticks=75.0 | clean_entry=False | max_fav_by_close_ticks=133.0 | close_vs_entry_ticks=108.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-57.0 | better_entry_30m_ticks=75.0 | best_exit_before_stop_ticks=14.0 | best_exit_et=10:39 | exit_capture_pct=-407.0 | next_level=4H 12-11 06:00 high | next_level_ticks=4.0 | trade=2025-12-11 10:35 long | trigger_et=10:25 | limit_placed_et=10:25 | fill_et=10:35 | wait_mins=10.0 | C=0.34 | swing=6875.25 | S=14.0 | str_h1=0.0 | str_h2=-0.62 | str_h3=0.37 | str_l1=0.5 | str_l2=1.0 | str_l3=0.34 | str_k1=1.0 | str_k2=-0.74 | str_k3=-0.25 | tp_level= | tp_index= | exit_price=6861.75 | risk_usd=140.0 | target_r=8.0 | r_result=-1.04 | mfe_r=0.25 | mae_r=1.0 | giveback_r=1.27 | day_open_to_entry_pts=8.0 | pre60_move_pts=11.0 | dist_from_day_high_pts=8.75 | dist_from_day_low_pts=38.0 | after60_move_pts=24.75 | target_hit_after_exit=False
- date=2026-04-16 | entry_et=10:06 | side=short | level= | kind= | entry=7058.0 | stop=7071.25 | target=6952.0 | risk_ticks=53.0 | target_ticks=424.0 | exit=stop | exit_et=11:09 | mins_in_trade=62.6 | qty=2 | pnl=-138.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=53.0 | mfe_ticks=41.0 | heat_before_1R_ticks=124.0 | clean_entry=False | max_fav_by_close_ticks=41.0 | close_vs_entry_ticks=-80.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-54.0 | better_entry_30m_ticks=18.0 | best_exit_before_stop_ticks=41.0 | best_exit_et=10:23 | exit_capture_pct=-132.0 | next_level=4H 04-15 18:00 low | next_level_ticks=10.0 | trade=2026-04-16 10:06 short | trigger_et=09:55 | limit_placed_et=09:55 | fill_et=10:06 | wait_mins=11.7 | C=0.44 | swing=7059.0 | S=13.25 | str_h1=-0.6 | str_h2=-0.38 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.58 | str_k1=1.0 | str_k2=-0.98 | str_k3=-0.36 | tp_level= | tp_index= | exit_price=7071.5 | risk_usd=132.5 | target_r=8.0 | r_result=-1.04 | mfe_r=0.77 | mae_r=1.0 | giveback_r=1.79 | day_open_to_entry_pts=13.5 | pre60_move_pts=21.0 | dist_from_day_high_pts=16.0 | dist_from_day_low_pts=11.5 | after60_move_pts=4.0 | target_hit_after_exit=False
- date=2026-07-09 | entry_et=09:40 | side=long | level= | kind= | entry=7551.0 | stop=7542.75 | target=7617.0 | risk_ticks=33.0 | target_ticks=264.0 | exit=stop | exit_et=10:15 | mins_in_trade=35.2 | qty=3 | pnl=-132.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=34.0 | mfe_ticks=62.0 | heat_before_1R_ticks=10.0 | clean_entry=False | max_fav_by_close_ticks=176.0 | close_vs_entry_ticks=127.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-34.0 | better_entry_30m_ticks=10.0 | best_exit_before_stop_ticks=62.0 | best_exit_et=09:56 | exit_capture_pct=-55.0 | next_level=4H 07-08 22:00 high | next_level_ticks=12.0 | trade=2026-07-09 09:40 long | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:40 | wait_mins=0.1 | C=0.36 | swing=7554.5 | S=8.25 | str_h1=0.0 | str_h2=0.6 | str_h3=0.43 | str_l1=0.5 | str_l2=1.0 | str_l3=-0.22 | str_k1=1.0 | str_k2=-0.86 | str_k3=-0.38 | tp_level= | tp_index= | exit_price=7542.5 | risk_usd=123.75 | target_r=8.0 | r_result=-1.07 | mfe_r=1.88 | mae_r=1.03 | giveback_r=2.91 | day_open_to_entry_pts=4.25 | pre60_move_pts=3.25 | dist_from_day_high_pts=6.25 | dist_from_day_low_pts=20.75 | after60_move_pts=28.25 | target_hit_after_exit=False
- date=2026-09-22 | entry_et=09:40 | side=long | level= | kind= | entry=7841.5 | stop=7833.5 | target=7905.5 | risk_ticks=32.0 | target_ticks=256.0 | exit=stop | exit_et=09:56 | mins_in_trade=16.2 | qty=3 | pnl=-128.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=32.0 | mfe_ticks=16.0 | heat_before_1R_ticks=77.0 | clean_entry=False | max_fav_by_close_ticks=21.0 | close_vs_entry_ticks=-5.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-33.0 | better_entry_30m_ticks=33.0 | best_exit_before_stop_ticks=16.0 | best_exit_et=09:41 | exit_capture_pct=-206.0 | next_level=4H 09-22 02:00 high | next_level_ticks=6.0 | trade=2026-09-22 09:40 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:40 | wait_mins=5.6 | C=0.57 | swing=7842.75 | S=8.0 | str_h1=-0.2 | str_h2=0.08 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=1.0 | str_k1=1.0 | str_k2=-0.88 | str_k3=-0.4 | tp_level= | tp_index= | exit_price=7833.25 | risk_usd=120.0 | target_r=8.0 | r_result=-1.07 | mfe_r=0.5 | mae_r=1.0 | giveback_r=1.53 | day_open_to_entry_pts=4.5 | pre60_move_pts=5.25 | dist_from_day_high_pts=7.0 | dist_from_day_low_pts=6.0 | after60_move_pts=12.5 | target_hit_after_exit=False

## v8_guard__own

82 trades, net $7,222, win 50%, PF 2.10, avg R 0.44

### by exit
```
          n  win%    net$   avg$  avgR    PF
exit                                        
flatten  48    65  4814.0  100.3  0.55  4.82
stop     25     4 -4716.0 -188.6 -0.93  0.11
target    9   100  7124.0  791.6  3.69   inf
```

### by hour
```
       n  win%    net$   avg$  avgR    PF
hour                                     
09    28    46  3788.0  135.3  0.71  2.10
10    27    63  2925.0  108.3  0.43  2.55
11     2     0  -349.0 -174.4 -0.90  0.00
13     3    33   209.0   69.6  0.91  2.16
14    20    45   654.0   32.7  0.20  1.97
15     2    50    -4.0   -2.2  0.02  0.71
```

### by side
```
        n  win%    net$   avg$  avgR    PF
side                                      
long   45    53  5097.0  113.3  0.53  2.75
short  37    46  2125.0   57.4  0.33  1.59
```

### by C_tercile
```
            n  win%    net$   avg$  avgR    PF
C_tercile                                     
low        28    39  2152.0   76.9  0.27  1.87
mid        27    56  1530.0   56.7  0.30  1.74
high       27    56  3540.0  131.1  0.76  2.76
```

### by with_day_move
```
                n  win%    net$   avg$  avgR    PF
with_day_move                                     
False           8    12  -265.0  -33.1 -0.24  0.54
True           74    54  7487.0  101.2  0.52  2.25
```

### by wait_bin
```
           n  win%    net$   avg$  avgR     PF
wait_bin                                      
<=2m      24    50  1290.0   53.7  0.38   1.84
2-5m      19    53  2814.0  148.1  0.60   3.24
5-10m     16    50  1070.0   66.8  0.40   1.64
10-20m    18    39   566.0   31.4  0.16   1.28
20-30m     5    80  1483.0  296.6  1.30  49.23
```

### by weekday
```
            n  win%    net$   avg$  avgR    PF
weekday                                       
Friday     14    50  1662.0  118.7  0.55  2.46
Monday     16    62  4310.0  269.4  0.94  5.99
Thursday   14    50   431.0   30.8  0.17  1.39
Tuesday    21    43   966.0   46.0  0.27  1.51
Wednesday  17    47  -147.0   -8.6  0.33  0.91
```

### lead-up medians, winners (41) vs losers (41)
```
                        winners  losers
day_open_to_entry_pts      8.50    6.75
pre60_move_pts            11.50   12.25
dist_from_day_high_pts    12.75    8.75
dist_from_day_low_pts     13.75   11.50
wait_mins                  4.50    5.00
C                          0.40    0.39
risk_usd                 210.00  205.00
target_r                   4.00    4.00
heat_before_1R_ticks      20.00   68.00
```

### best 5 trades
- date=2026-10-30 | entry_et=09:39 | side=short | level= | kind= | entry=7662.25 | stop=7678.25 | target=7598.25 | risk_ticks=64.0 | target_ticks=256.0 | exit=target | exit_et=13:50 | mins_in_trade=251.6 | qty=4 | pnl=1241.5 | partial_qty=2 | partial_pnl=604.5 | mae_ticks=30.0 | mfe_ticks=257.0 | heat_before_1R_ticks=30.0 | clean_entry=False | max_fav_by_close_ticks=416.0 | close_vs_entry_ticks=190.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=249.5 | better_entry_30m_ticks=30.0 | best_exit_before_stop_ticks=416.0 | best_exit_et=14:52 | exit_capture_pct=60.0 | next_level= | next_level_ticks= | trade=2026-10-30 09:39 short | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:39 | wait_mins=4.1 | C=0.56 | swing=7664.0 | S=16.0 | str_h1=0.6 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.87 | str_k1=1.0 | str_k2=-0.97 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7598.25 | risk_usd=320.0 | target_r=4.0 | r_result=3.88 | mfe_r=4.02 | mae_r=0.47 | giveback_r=0.12 | day_open_to_entry_pts=7.25 | pre60_move_pts=18.0 | dist_from_day_high_pts=7.75 | dist_from_day_low_pts=12.5 | after60_move_pts=38.25 | target_hit_after_exit=
- date=2026-09-21 | entry_et=10:05 | side=long | level= | kind= | entry=7770.25 | stop=7762.5 | target=7801.25 | risk_ticks=31.0 | target_ticks=124.0 | exit=target | exit_et=11:38 | mins_in_trade=92.8 | qty=7 | pnl=1039.5 | partial_qty=4 | partial_pnl=579.0 | mae_ticks=10.0 | mfe_ticks=125.0 | heat_before_1R_ticks=10.0 | clean_entry=False | max_fav_by_close_ticks=308.0 | close_vs_entry_ticks=259.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=120.0 | better_entry_30m_ticks=10.0 | best_exit_before_stop_ticks=308.0 | best_exit_et=15:39 | exit_capture_pct=39.0 | next_level=4H 09-21 06:00 high | next_level_ticks=19.0 | trade=2026-09-21 10:05 long | trigger_et=09:55 | limit_placed_et=09:55 | fill_et=10:05 | wait_mins=10.4 | C=0.3 | swing=7771.25 | S=7.75 | str_h1=-0.2 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.65 | str_k1=0.0 | str_k2=-0.98 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7801.25 | risk_usd=271.25 | target_r=4.0 | r_result=3.83 | mfe_r=4.03 | mae_r=0.32 | giveback_r=0.16 | day_open_to_entry_pts=9.75 | pre60_move_pts=11.0 | dist_from_day_high_pts=5.75 | dist_from_day_low_pts=12.0 | after60_move_pts=23.5 | target_hit_after_exit=
- date=2026-08-11 | entry_et=10:00 | side=short | level= | kind= | entry=7785.5 | stop=7795.75 | target=7744.5 | risk_ticks=41.0 | target_ticks=164.0 | exit=target | exit_et=14:28 | mins_in_trade=268.1 | qty=5 | pnl=983.75 | partial_qty=3 | partial_pnl=576.75 | mae_ticks=6.0 | mfe_ticks=165.0 | heat_before_1R_ticks=6.0 | clean_entry=False | max_fav_by_close_ticks=190.0 | close_vs_entry_ticks=144.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=158.6 | better_entry_30m_ticks=6.0 | best_exit_before_stop_ticks=190.0 | best_exit_et=14:29 | exit_capture_pct=83.0 | next_level=4H 08-11 02:00 high | next_level_ticks=4.0 | trade=2026-08-11 10:00 short | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=10:00 | wait_mins=25.9 | C=0.3 | swing=7785.25 | S=10.25 | str_h1=-0.2 | str_h2=-0.82 | str_h3=0.02 | str_l1=0.5 | str_l2=1.0 | str_l3=0.36 | str_k1=1.0 | str_k2=-0.03 | str_k3=-0.39 | tp_level= | tp_index= | exit_price=7744.5 | risk_usd=256.25 | target_r=4.0 | r_result=3.84 | mfe_r=4.02 | mae_r=0.15 | giveback_r=0.16 | day_open_to_entry_pts=6.25 | pre60_move_pts=8.5 | dist_from_day_high_pts=7.0 | dist_from_day_low_pts=13.75 | after60_move_pts=6.5 | target_hit_after_exit=
- date=2026-08-03 | entry_et=09:40 | side=long | level= | kind= | entry=7565.0 | stop=7552.75 | target=7614.0 | risk_ticks=49.0 | target_ticks=196.0 | exit=target | exit_et=12:16 | mins_in_trade=156.2 | qty=4 | pnl=949.0 | partial_qty=2 | partial_pnl=462.0 | mae_ticks=16.0 | mfe_ticks=197.0 | heat_before_1R_ticks=16.0 | clean_entry=False | max_fav_by_close_ticks=291.0 | close_vs_entry_ticks=256.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=191.0 | better_entry_30m_ticks=16.0 | best_exit_before_stop_ticks=291.0 | best_exit_et=15:02 | exit_capture_pct=66.0 | next_level=4H 08-03 02:00 high | next_level_ticks=4.0 | trade=2026-08-03 09:40 long | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:40 | wait_mins=0.3 | C=0.49 | swing=7566.25 | S=12.25 | str_h1=-0.2 | str_h2=0.46 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.39 | str_k1=1.0 | str_k2=-0.84 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7614.0 | risk_usd=245.0 | target_r=4.0 | r_result=3.87 | mfe_r=4.02 | mae_r=0.33 | giveback_r=0.12 | day_open_to_entry_pts=18.75 | pre60_move_pts=7.0 | dist_from_day_high_pts=6.0 | dist_from_day_low_pts=22.25 | after60_move_pts=4.5 | target_hit_after_exit=
- date=2026-10-05 | entry_et=09:44 | side=long | level= | kind= | entry=7784.75 | stop=7764.5 | target=7865.75 | risk_ticks=81.0 | target_ticks=324.0 | exit=flatten | exit_et=15:15 | mins_in_trade=330.5 | qty=3 | pnl=865.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=15.0 | mfe_ticks=239.0 | heat_before_1R_ticks=15.0 | clean_entry=False | max_fav_by_close_ticks=251.0 | close_vs_entry_ticks=159.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=232.0 | better_entry_30m_ticks=15.0 | best_exit_before_stop_ticks=251.0 | best_exit_et=15:19 | exit_capture_pct=92.0 | next_level=4H 10-04 22:00 high | next_level_ticks=15.0 | trade=2026-10-05 09:44 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:44 | wait_mins=9.5 | C=0.39 | swing=7780.5 | S=20.25 | str_h1=0.0 | str_h2=-0.02 | str_h3=0.39 | str_l1=0.5 | str_l2=1.0 | str_l3=0.36 | str_k1=1.0 | str_k2=-0.77 | str_k3=-0.42 | tp_level= | tp_index= | exit_price=7842.75 | risk_usd=303.75 | target_r=4.0 | r_result=2.85 | mfe_r=2.95 | mae_r=0.19 | giveback_r=0.09 | day_open_to_entry_pts=6.25 | pre60_move_pts=13.5 | dist_from_day_high_pts=6.5 | dist_from_day_low_pts=6.5 | after60_move_pts=4.75 | target_hit_after_exit=

### worst 5 trades
- date=2026-10-09 | entry_et=09:50 | side=short | level= | kind= | entry=7835.0 | stop=7854.25 | target=7758.0 | risk_ticks=77.0 | target_ticks=308.0 | exit=stop | exit_et=12:16 | mins_in_trade=145.3 | qty=4 | pnl=-396.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=77.0 | mfe_ticks=19.0 | heat_before_1R_ticks=142.0 | clean_entry=False | max_fav_by_close_ticks=19.0 | close_vs_entry_ticks=-100.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-78.0 | better_entry_30m_ticks=26.0 | best_exit_before_stop_ticks=19.0 | best_exit_et=10:04 | exit_capture_pct=-411.0 | next_level=4H 10-09 02:00 low | next_level_ticks=11.0 | trade=2026-10-09 09:50 short | trigger_et=09:45 | limit_placed_et=09:45 | fill_et=09:50 | wait_mins=5.9 | C=0.34 | swing=7832.75 | S=19.25 | str_h1=0.0 | str_h2=-0.62 | str_h3=0.11 | str_l1=0.5 | str_l2=1.0 | str_l3=0.36 | str_k1=1.0 | str_k2=-0.21 | str_k3=-0.34 | tp_level= | tp_index= | exit_price=7854.5 | risk_usd=385.0 | target_r=4.0 | r_result=-1.03 | mfe_r=0.25 | mae_r=1.0 | giveback_r=1.26 | day_open_to_entry_pts=3.0 | pre60_move_pts=6.75 | dist_from_day_high_pts=9.0 | dist_from_day_low_pts=8.25 | after60_move_pts=1.5 | target_hit_after_exit=False
- date=2026-10-13 | entry_et=09:52 | side=long | level= | kind= | entry=7856.0 | stop=7848.0 | target=7880.5 | risk_ticks=32.0 | target_ticks=98.0 | exit=stop | exit_et=10:06 | mins_in_trade=14.6 | qty=9 | pnl=-384.75 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=32.0 | mfe_ticks=19.0 | heat_before_1R_ticks=86.0 | clean_entry=False | max_fav_by_close_ticks=20.0 | close_vs_entry_ticks=-1.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-33.0 | better_entry_30m_ticks=37.0 | best_exit_before_stop_ticks=19.0 | best_exit_et=09:53 | exit_capture_pct=-174.0 | next_level=4H 10-12 06:00 low | next_level_ticks=7.0 | trade=2026-10-13 09:52 long | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:52 | wait_mins=12.0 | C=0.32 | swing=7856.0 | S=8.0 | str_h1=-0.2 | str_h2=-0.61 | str_h3=0.4 | str_l1=0.5 | str_l2=1.0 | str_l3=0.35 | str_k1=1.0 | str_k2=-0.8 | str_k3=-0.46 | tp_level=7880.5 | tp_index=0.0 | exit_price=7847.75 | risk_usd=360.0 | target_r=3.06 | r_result=-1.07 | mfe_r=0.59 | mae_r=1.0 | giveback_r=1.62 | day_open_to_entry_pts=6.75 | pre60_move_pts=9.25 | dist_from_day_high_pts=7.25 | dist_from_day_low_pts=9.0 | after60_move_pts=6.0 | target_hit_after_exit=False
- date=2026-10-21 | entry_et=10:23 | side=short | level= | kind= | entry=7761.0 | stop=7784.5 | target=7667.0 | risk_ticks=94.0 | target_ticks=376.0 | exit=stop | exit_et=11:16 | mins_in_trade=53.1 | qty=3 | pnl=-360.75 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=94.0 | mfe_ticks=21.0 | heat_before_1R_ticks=205.0 | clean_entry=False | max_fav_by_close_ticks=21.0 | close_vs_entry_ticks=-171.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-95.0 | better_entry_30m_ticks=73.0 | best_exit_before_stop_ticks=21.0 | best_exit_et=10:25 | exit_capture_pct=-452.0 | next_level=4H 10-21 06:00 low | next_level_ticks=12.0 | trade=2026-10-21 10:23 short | trigger_et=10:10 | limit_placed_et=10:10 | fill_et=10:23 | wait_mins=13.4 | C=0.44 | swing=7758.0 | S=23.5 | str_h1=0.0 | str_h2=-0.5 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.35 | str_k1=1.0 | str_k2=-0.97 | str_k3=-0.45 | tp_level= | tp_index= | exit_price=7784.75 | risk_usd=352.5 | target_r=4.0 | r_result=-1.02 | mfe_r=0.22 | mae_r=1.0 | giveback_r=1.23 | day_open_to_entry_pts=18.25 | pre60_move_pts=24.25 | dist_from_day_high_pts=19.75 | dist_from_day_low_pts=10.0 | after60_move_pts=8.5 | target_hit_after_exit=False
- date=2026-09-22 | entry_et=09:40 | side=long | level= | kind= | entry=7841.5 | stop=7833.5 | target=7873.5 | risk_ticks=32.0 | target_ticks=128.0 | exit=stop | exit_et=09:56 | mins_in_trade=16.2 | qty=8 | pnl=-342.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=32.0 | mfe_ticks=16.0 | heat_before_1R_ticks=77.0 | clean_entry=False | max_fav_by_close_ticks=21.0 | close_vs_entry_ticks=-5.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-33.0 | better_entry_30m_ticks=33.0 | best_exit_before_stop_ticks=16.0 | best_exit_et=09:41 | exit_capture_pct=-206.0 | next_level=4H 09-22 02:00 high | next_level_ticks=6.0 | trade=2026-09-22 09:40 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:40 | wait_mins=5.6 | C=0.57 | swing=7842.75 | S=8.0 | str_h1=-0.2 | str_h2=0.08 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=1.0 | str_k1=1.0 | str_k2=-0.88 | str_k3=-0.4 | tp_level= | tp_index= | exit_price=7833.25 | risk_usd=320.0 | target_r=4.0 | r_result=-1.07 | mfe_r=0.5 | mae_r=1.0 | giveback_r=1.53 | day_open_to_entry_pts=4.5 | pre60_move_pts=5.25 | dist_from_day_high_pts=7.0 | dist_from_day_low_pts=6.0 | after60_move_pts=12.5 | target_hit_after_exit=False
- date=2026-08-24 | entry_et=09:40 | side=short | level= | kind= | entry=7668.75 | stop=7683.0 | target=7611.75 | risk_ticks=57.0 | target_ticks=228.0 | exit=stop | exit_et=12:00 | mins_in_trade=140.2 | qty=4 | pnl=-296.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=59.0 | mfe_ticks=55.0 | heat_before_1R_ticks=71.0 | clean_entry=False | max_fav_by_close_ticks=55.0 | close_vs_entry_ticks=-14.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-58.0 | better_entry_30m_ticks=21.0 | best_exit_before_stop_ticks=55.0 | best_exit_et=09:45 | exit_capture_pct=-105.0 | next_level=4H 08-21 02:00 low | next_level_ticks=6.0 | trade=2026-08-24 09:40 short | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:40 | wait_mins=0.1 | C=0.41 | swing=7669.25 | S=14.25 | str_h1=0.0 | str_h2=0.54 | str_h3=0.4 | str_l1=0.5 | str_l2=1.0 | str_l3=0.23 | str_k1=1.0 | str_k2=-0.81 | str_k3=-0.47 | tp_level= | tp_index= | exit_price=7683.25 | risk_usd=285.0 | target_r=4.0 | r_result=-1.04 | mfe_r=0.96 | mae_r=1.04 | giveback_r=1.98 | day_open_to_entry_pts=13.0 | pre60_move_pts=9.0 | dist_from_day_high_pts=14.0 | dist_from_day_low_pts=4.0 | after60_move_pts=8.75 | target_hit_after_exit=False

## v8_guard_run8__own

80 trades, net $8,304, win 50%, PF 2.37, avg R 0.51

### by exit
```
          n  win%    net$    avg$  avgR    PF
exit                                         
flatten  48    69  7812.0   162.7  0.87  8.53
stop     31    19 -1310.0   -42.2 -0.28  0.74
target    1   100  1802.0  1802.2  7.75   inf
```

### by hour
```
       n  win%    net$   avg$  avgR    PF
hour                                     
09    28    46  4771.0  170.4  0.81  2.48
10    27    59  2742.0  101.5  0.49  2.49
11     2     0  -349.0 -174.4 -0.90  0.00
13     3    33   172.0   57.2  0.72  2.07
14    19    47   958.0   50.4  0.22  2.84
15     1   100    11.0   11.0  0.10   inf
```

### by side
```
        n  win%    net$   avg$  avgR    PF
side                                      
long   44    52  4908.0  111.5  0.56  2.74
short  36    47  3396.0   94.3  0.44  2.04
```

### by C_tercile
```
            n  win%    net$   avg$  avgR    PF
C_tercile                                     
low        27    41  3442.0  127.5  0.49  2.51
mid        26    58  1842.0   70.8  0.36  2.02
high       27    52  3021.0  111.9  0.67  2.51
```

### by with_day_move
```
                n  win%    net$   avg$  avgR    PF
with_day_move                                     
False           8    12   -81.0  -10.1 -0.24  0.84
True           72    54  8385.0  116.5  0.59  2.50
```

### by wait_bin
```
           n  win%    net$   avg$  avgR     PF
wait_bin                                      
<=2m      22    55  1756.0   79.8  0.58   2.26
2-5m      19    53  3194.0  168.1  0.59   3.80
5-10m     16    50  1030.0   64.4  0.35   1.64
10-20m    18    33   977.0   54.3  0.26   1.51
20-30m     5    80  1348.0  269.6  1.25  44.84
```

### by weekday
```
            n  win%    net$   avg$  avgR    PF
weekday                                       
Friday     14    50  2672.0  190.8  0.71  3.48
Monday     15    67  4552.0  303.5  1.21  6.37
Thursday   14    50   829.0   59.2  0.28  1.78
Tuesday    20    40   453.0   22.7  0.19  1.26
Wednesday  17    47  -202.0  -11.9  0.27  0.85
```

### lead-up medians, winners (40) vs losers (40)
```
                        winners  losers
day_open_to_entry_pts      8.62    6.62
pre60_move_pts            11.50   12.25
dist_from_day_high_pts    13.25    8.75
dist_from_day_low_pts     14.25   11.75
wait_mins                  4.30    5.30
C                          0.40    0.40
risk_usd                 171.25  191.25
target_r                   8.00    8.00
heat_before_1R_ticks      20.50   68.50
```

### best 5 trades
- date=2026-09-21 | entry_et=10:05 | side=long | level= | kind= | entry=7770.25 | stop=7762.5 | target=7832.25 | risk_ticks=31.0 | target_ticks=248.0 | exit=target | exit_et=14:14 | mins_in_trade=249.2 | qty=6 | pnl=1802.25 | partial_qty=3 | partial_pnl=876.75 | mae_ticks=10.0 | mfe_ticks=249.0 | heat_before_1R_ticks=10.0 | clean_entry=False | max_fav_by_close_ticks=308.0 | close_vs_entry_ticks=259.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=241.5 | better_entry_30m_ticks=10.0 | best_exit_before_stop_ticks=308.0 | best_exit_et=15:39 | exit_capture_pct=78.0 | next_level=4H 09-21 06:00 high | next_level_ticks=19.0 | trade=2026-09-21 10:05 long | trigger_et=09:55 | limit_placed_et=09:55 | fill_et=10:05 | wait_mins=10.4 | C=0.3 | swing=7771.25 | S=7.75 | str_h1=-0.2 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.65 | str_k1=0.0 | str_k2=-0.98 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7832.25 | risk_usd=232.5 | target_r=8.0 | r_result=7.75 | mfe_r=8.03 | mae_r=0.32 | giveback_r=0.24 | day_open_to_entry_pts=9.75 | pre60_move_pts=11.0 | dist_from_day_high_pts=5.75 | dist_from_day_low_pts=12.0 | after60_move_pts=12.5 | target_hit_after_exit=
- date=2026-10-30 | entry_et=09:39 | side=short | level= | kind= | entry=7662.25 | stop=7678.25 | target=7534.25 | risk_ticks=64.0 | target_ticks=512.0 | exit=stop | exit_et=15:10 | mins_in_trade=331.5 | qty=5 | pnl=1786.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=30.0 | mfe_ticks=416.0 | heat_before_1R_ticks=30.0 | clean_entry=False | max_fav_by_close_ticks=416.0 | close_vs_entry_ticks=190.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=287.0 | better_entry_30m_ticks=30.0 | best_exit_before_stop_ticks=416.0 | best_exit_et=14:52 | exit_capture_pct=69.0 | next_level= | next_level_ticks= | trade=2026-10-30 09:39 short | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:39 | wait_mins=4.1 | C=0.56 | swing=7664.0 | S=16.0 | str_h1=0.6 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.87 | str_k1=1.0 | str_k2=-0.97 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7590.5 | risk_usd=400.0 | target_r=8.0 | r_result=4.47 | mfe_r=6.5 | mae_r=0.47 | giveback_r=2.02 | day_open_to_entry_pts=7.25 | pre60_move_pts=18.0 | dist_from_day_high_pts=7.75 | dist_from_day_low_pts=12.5 | after60_move_pts=17.75 | target_hit_after_exit=False
- date=2026-10-16 | entry_et=09:44 | side=short | level= | kind= | entry=7789.5 | stop=7807.75 | target=7643.5 | risk_ticks=73.0 | target_ticks=584.0 | exit=flatten | exit_et=15:15 | mins_in_trade=330.3 | qty=3 | pnl=1330.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=28.0 | mfe_ticks=454.0 | heat_before_1R_ticks=28.0 | clean_entry=False | max_fav_by_close_ticks=454.0 | close_vs_entry_ticks=355.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=356.0 | better_entry_30m_ticks=18.0 | best_exit_before_stop_ticks=454.0 | best_exit_et=15:07 | exit_capture_pct=78.0 | next_level=4H 10-15 22:00 low | next_level_ticks=9.0 | trade=2026-10-16 09:44 short | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:44 | wait_mins=4.7 | C=0.32 | swing=7792.5 | S=18.25 | str_h1=-0.6 | str_h2=-0.28 | str_h3=0.15 | str_l1=0.5 | str_l2=1.0 | str_l3=0.34 | str_k1=1.0 | str_k2=-0.29 | str_k3=-0.2 | tp_level= | tp_index= | exit_price=7700.5 | risk_usd=273.75 | target_r=8.0 | r_result=4.86 | mfe_r=6.22 | mae_r=0.38 | giveback_r=1.34 | day_open_to_entry_pts=13.25 | pre60_move_pts=14.5 | dist_from_day_high_pts=13.75 | dist_from_day_low_pts=9.0 | after60_move_pts=12.25 | target_hit_after_exit=
- date=2026-08-03 | entry_et=09:40 | side=long | level= | kind= | entry=7565.0 | stop=7552.75 | target=7663.0 | risk_ticks=49.0 | target_ticks=392.0 | exit=flatten | exit_et=15:15 | mins_in_trade=334.7 | qty=3 | pnl=1019.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=16.0 | mfe_ticks=291.0 | heat_before_1R_ticks=16.0 | clean_entry=False | max_fav_by_close_ticks=291.0 | close_vs_entry_ticks=256.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=273.0 | better_entry_30m_ticks=16.0 | best_exit_before_stop_ticks=291.0 | best_exit_et=15:02 | exit_capture_pct=94.0 | next_level=4H 08-03 02:00 high | next_level_ticks=4.0 | trade=2026-08-03 09:40 long | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:40 | wait_mins=0.3 | C=0.49 | swing=7566.25 | S=12.25 | str_h1=-0.2 | str_h2=0.46 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.39 | str_k1=1.0 | str_k2=-0.84 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7633.25 | risk_usd=183.75 | target_r=8.0 | r_result=5.55 | mfe_r=5.94 | mae_r=0.33 | giveback_r=0.37 | day_open_to_entry_pts=18.75 | pre60_move_pts=7.0 | dist_from_day_high_pts=6.0 | dist_from_day_low_pts=22.25 | after60_move_pts=4.0 | target_hit_after_exit=
- date=2026-10-05 | entry_et=09:44 | side=long | level= | kind= | entry=7784.75 | stop=7764.5 | target=7946.75 | risk_ticks=81.0 | target_ticks=648.0 | exit=flatten | exit_et=15:15 | mins_in_trade=330.5 | qty=3 | pnl=865.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=15.0 | mfe_ticks=239.0 | heat_before_1R_ticks=15.0 | clean_entry=False | max_fav_by_close_ticks=251.0 | close_vs_entry_ticks=159.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=232.0 | better_entry_30m_ticks=15.0 | best_exit_before_stop_ticks=251.0 | best_exit_et=15:19 | exit_capture_pct=92.0 | next_level=4H 10-04 22:00 high | next_level_ticks=15.0 | trade=2026-10-05 09:44 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:44 | wait_mins=9.5 | C=0.39 | swing=7780.5 | S=20.25 | str_h1=0.0 | str_h2=-0.02 | str_h3=0.39 | str_l1=0.5 | str_l2=1.0 | str_l3=0.36 | str_k1=1.0 | str_k2=-0.77 | str_k3=-0.42 | tp_level= | tp_index= | exit_price=7842.75 | risk_usd=303.75 | target_r=8.0 | r_result=2.85 | mfe_r=2.95 | mae_r=0.19 | giveback_r=0.09 | day_open_to_entry_pts=6.25 | pre60_move_pts=13.5 | dist_from_day_high_pts=6.5 | dist_from_day_low_pts=6.5 | after60_move_pts=4.75 | target_hit_after_exit=

### worst 5 trades
- date=2026-10-09 | entry_et=09:50 | side=short | level= | kind= | entry=7835.0 | stop=7854.25 | target=7681.0 | risk_ticks=77.0 | target_ticks=616.0 | exit=stop | exit_et=12:16 | mins_in_trade=145.3 | qty=4 | pnl=-396.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=77.0 | mfe_ticks=19.0 | heat_before_1R_ticks=142.0 | clean_entry=False | max_fav_by_close_ticks=19.0 | close_vs_entry_ticks=-100.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-78.0 | better_entry_30m_ticks=26.0 | best_exit_before_stop_ticks=19.0 | best_exit_et=10:04 | exit_capture_pct=-411.0 | next_level=4H 10-09 02:00 low | next_level_ticks=11.0 | trade=2026-10-09 09:50 short | trigger_et=09:45 | limit_placed_et=09:45 | fill_et=09:50 | wait_mins=5.9 | C=0.34 | swing=7832.75 | S=19.25 | str_h1=0.0 | str_h2=-0.62 | str_h3=0.11 | str_l1=0.5 | str_l2=1.0 | str_l3=0.36 | str_k1=1.0 | str_k2=-0.21 | str_k3=-0.34 | tp_level= | tp_index= | exit_price=7854.5 | risk_usd=385.0 | target_r=8.0 | r_result=-1.03 | mfe_r=0.25 | mae_r=1.0 | giveback_r=1.26 | day_open_to_entry_pts=3.0 | pre60_move_pts=6.75 | dist_from_day_high_pts=9.0 | dist_from_day_low_pts=8.25 | after60_move_pts=1.5 | target_hit_after_exit=False
- date=2026-10-21 | entry_et=10:23 | side=short | level= | kind= | entry=7761.0 | stop=7784.5 | target=7573.0 | risk_ticks=94.0 | target_ticks=752.0 | exit=stop | exit_et=11:16 | mins_in_trade=53.1 | qty=3 | pnl=-360.75 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=94.0 | mfe_ticks=21.0 | heat_before_1R_ticks=205.0 | clean_entry=False | max_fav_by_close_ticks=21.0 | close_vs_entry_ticks=-171.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-95.0 | better_entry_30m_ticks=73.0 | best_exit_before_stop_ticks=21.0 | best_exit_et=10:25 | exit_capture_pct=-452.0 | next_level=4H 10-21 06:00 low | next_level_ticks=12.0 | trade=2026-10-21 10:23 short | trigger_et=10:10 | limit_placed_et=10:10 | fill_et=10:23 | wait_mins=13.4 | C=0.44 | swing=7758.0 | S=23.5 | str_h1=0.0 | str_h2=-0.5 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.35 | str_k1=1.0 | str_k2=-0.97 | str_k3=-0.45 | tp_level= | tp_index= | exit_price=7784.75 | risk_usd=352.5 | target_r=8.0 | r_result=-1.02 | mfe_r=0.22 | mae_r=1.0 | giveback_r=1.23 | day_open_to_entry_pts=18.25 | pre60_move_pts=24.25 | dist_from_day_high_pts=19.75 | dist_from_day_low_pts=10.0 | after60_move_pts=8.5 | target_hit_after_exit=False
- date=2026-09-22 | entry_et=09:40 | side=long | level= | kind= | entry=7841.5 | stop=7833.5 | target=7905.5 | risk_ticks=32.0 | target_ticks=256.0 | exit=stop | exit_et=09:56 | mins_in_trade=16.2 | qty=8 | pnl=-342.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=32.0 | mfe_ticks=16.0 | heat_before_1R_ticks=77.0 | clean_entry=False | max_fav_by_close_ticks=21.0 | close_vs_entry_ticks=-5.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-33.0 | better_entry_30m_ticks=33.0 | best_exit_before_stop_ticks=16.0 | best_exit_et=09:41 | exit_capture_pct=-206.0 | next_level=4H 09-22 02:00 high | next_level_ticks=6.0 | trade=2026-09-22 09:40 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:40 | wait_mins=5.6 | C=0.57 | swing=7842.75 | S=8.0 | str_h1=-0.2 | str_h2=0.08 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=1.0 | str_k1=1.0 | str_k2=-0.88 | str_k3=-0.4 | tp_level= | tp_index= | exit_price=7833.25 | risk_usd=320.0 | target_r=8.0 | r_result=-1.07 | mfe_r=0.5 | mae_r=1.0 | giveback_r=1.53 | day_open_to_entry_pts=4.5 | pre60_move_pts=5.25 | dist_from_day_high_pts=7.0 | dist_from_day_low_pts=6.0 | after60_move_pts=12.5 | target_hit_after_exit=False
- date=2026-10-13 | entry_et=09:52 | side=long | level= | kind= | entry=7856.0 | stop=7848.0 | target=7920.0 | risk_ticks=32.0 | target_ticks=256.0 | exit=stop | exit_et=10:06 | mins_in_trade=14.6 | qty=8 | pnl=-342.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=32.0 | mfe_ticks=19.0 | heat_before_1R_ticks=86.0 | clean_entry=False | max_fav_by_close_ticks=20.0 | close_vs_entry_ticks=-1.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-33.0 | better_entry_30m_ticks=37.0 | best_exit_before_stop_ticks=19.0 | best_exit_et=09:53 | exit_capture_pct=-174.0 | next_level=4H 10-12 06:00 low | next_level_ticks=7.0 | trade=2026-10-13 09:52 long | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:52 | wait_mins=12.0 | C=0.32 | swing=7856.0 | S=8.0 | str_h1=-0.2 | str_h2=-0.61 | str_h3=0.4 | str_l1=0.5 | str_l2=1.0 | str_l3=0.35 | str_k1=1.0 | str_k2=-0.8 | str_k3=-0.46 | tp_level= | tp_index= | exit_price=7847.75 | risk_usd=320.0 | target_r=8.0 | r_result=-1.07 | mfe_r=0.59 | mae_r=1.0 | giveback_r=1.62 | day_open_to_entry_pts=6.75 | pre60_move_pts=9.25 | dist_from_day_high_pts=7.25 | dist_from_day_low_pts=9.0 | after60_move_pts=6.0 | target_hit_after_exit=False
- date=2026-08-24 | entry_et=09:40 | side=short | level= | kind= | entry=7668.75 | stop=7683.0 | target=7554.75 | risk_ticks=57.0 | target_ticks=456.0 | exit=stop | exit_et=12:00 | mins_in_trade=140.2 | qty=4 | pnl=-296.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=59.0 | mfe_ticks=55.0 | heat_before_1R_ticks=71.0 | clean_entry=False | max_fav_by_close_ticks=55.0 | close_vs_entry_ticks=-14.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-58.0 | better_entry_30m_ticks=21.0 | best_exit_before_stop_ticks=55.0 | best_exit_et=09:45 | exit_capture_pct=-105.0 | next_level=4H 08-21 02:00 low | next_level_ticks=6.0 | trade=2026-08-24 09:40 short | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:40 | wait_mins=0.1 | C=0.41 | swing=7669.25 | S=14.25 | str_h1=0.0 | str_h2=0.54 | str_h3=0.4 | str_l1=0.5 | str_l2=1.0 | str_l3=0.23 | str_k1=1.0 | str_k2=-0.81 | str_k3=-0.47 | tp_level= | tp_index= | exit_price=7683.25 | risk_usd=285.0 | target_r=8.0 | r_result=-1.04 | mfe_r=0.96 | mae_r=1.04 | giveback_r=1.98 | day_open_to_entry_pts=13.0 | pre60_move_pts=9.0 | dist_from_day_high_pts=14.0 | dist_from_day_low_pts=4.0 | after60_move_pts=8.75 | target_hit_after_exit=False

## Discrepancy audit

```
pnl_mismatch                       v7_guard__own    0
pnl_mismatch                       v7_guard_run8__own 0
pnl_mismatch                       v8_guard__own    0
pnl_mismatch                       v8_guard_run8__own 0
limit_fill_not_at_limit            v7_guard__own    0
limit_fill_not_at_limit            v7_guard_run8__own 0
limit_fill_not_at_limit            v8_guard__own    0
limit_fill_not_at_limit            v8_guard_run8__own 0
stop_slippage_exceeded             v7_guard__own    0
stop_slippage_exceeded             v7_guard_run8__own 0
stop_slippage_exceeded             v8_guard__own    0
stop_slippage_exceeded             v8_guard_run8__own 0
loss_over_cap                      v7_guard__own    0
loss_over_cap                      v7_guard_run8__own 0
loss_over_cap                      v8_guard__own    0
loss_over_cap                      v8_guard_run8__own 0
target_closer_than_min_r           v7_guard__own    0
target_closer_than_min_r           v7_guard_run8__own 0
target_closer_than_min_r           v8_guard__own    0
target_closer_than_min_r           v8_guard_run8__own 0
trigger_outside_killzone           v7_guard__own    0
trigger_outside_killzone           v7_guard_run8__own 0
trigger_outside_killzone           v8_guard__own    0
trigger_outside_killzone           v8_guard_run8__own 0
fill_outside_killzone              v7_guard__own    2
fill_outside_killzone              v7_guard_run8__own 2
fill_outside_killzone              v8_guard__own    2
fill_outside_killzone              v8_guard_run8__own 2
entry_at_or_after_flatten          v7_guard__own    0
entry_at_or_after_flatten          v7_guard_run8__own 0
entry_at_or_after_flatten          v8_guard__own    0
entry_at_or_after_flatten          v8_guard_run8__own 0
flatten_exit_off_time              v7_guard__own    0
flatten_exit_off_time              v7_guard_run8__own 0
flatten_exit_off_time              v8_guard__own    0
flatten_exit_off_time              v8_guard_run8__own 0
over_max_trades_per_day            v7_guard__own    0
over_max_trades_per_day            v7_guard_run8__own 0
over_max_trades_per_day            v8_guard__own    0
over_max_trades_per_day            v8_guard_run8__own 0
after_daily_loss_limit             v7_guard__own    0
after_daily_loss_limit             v7_guard_run8__own 0
after_daily_loss_limit             v8_guard__own    0
after_daily_loss_limit             v8_guard_run8__own 0
c_gate_violated                    v7_guard__own    0
c_gate_violated                    v7_guard_run8__own 0
c_gate_violated                    v8_guard__own    0
c_gate_violated                    v8_guard_run8__own 0
entry_without_exit                 v7_guard__own    0
entry_without_exit                 v7_guard_run8__own 0
entry_without_exit                 v8_guard__own    0
entry_without_exit                 v8_guard_run8__own 0
exit_without_entry                 v7_guard__own    0
exit_without_entry                 v7_guard_run8__own 0
exit_without_entry                 v8_guard__own    0
exit_without_entry                 v8_guard_run8__own 0
overlapping_positions              v7_guard__own    0
overlapping_positions              v7_guard_run8__own 0
overlapping_positions              v8_guard__own    0
overlapping_positions              v8_guard_run8__own 0
qty_not_risk_sized                 v7_guard__own    0
qty_not_risk_sized                 v7_guard_run8__own 0
qty_not_risk_sized                 v8_guard__own    0
qty_not_risk_sized                 v8_guard_run8__own 0
signal_side_mismatch               v7_guard__own    0
signal_side_mismatch               v7_guard_run8__own 0
signal_side_mismatch               v8_guard__own    0
signal_side_mismatch               v8_guard_run8__own 0
cross_model_plan_differs           all              191
```
