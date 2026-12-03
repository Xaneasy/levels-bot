# Trade analysis

## v5_blend__own

96 trades, net $3,840, win 53%, PF 1.99, avg R 0.39

### by exit
```
          n  win%    net$   avg$  avgR    PF
exit                                        
flatten  56    73  3715.0   66.3  0.60  9.95
stop     31     3 -3160.0 -101.9 -0.94  0.08
target    9   100  3285.0  365.0  3.72   inf
```

### by hour
```
       n  win%    net$  avg$  avgR    PF
hour                                    
09    33    48  1961.0  59.4  0.62  2.11
10    37    59  1165.0  31.5  0.29  1.71
11     2     0  -157.0 -78.4 -0.90  0.00
13     4    50   335.0  83.8  0.84  3.37
14    18    56   532.0  29.6  0.29  4.56
15     2    50     3.0   1.6  0.02  1.42
```

### by side
```
        n  win%    net$  avg$  avgR    PF
side                                     
long   53    57  2507.0  47.3  0.44  2.21
short  43    49  1333.0  31.0  0.33  1.74
```

### by C_tercile
```
            n  win%    net$  avg$  avgR    PF
C_tercile                                    
low        32    47   979.0  30.6  0.29  1.69
mid        32    56   934.0  29.2  0.30  1.79
high       32    56  1928.0  60.2  0.60  2.52
```

### by with_day_move
```
                n  win%    net$  avg$  avgR    PF
with_day_move                                    
False           8    25   -11.0  -1.4 -0.05  0.95
True           88    56  3851.0  43.8  0.43  2.05
```

### by wait_bin
```
           n  win%    net$   avg$  avgR     PF
wait_bin                                      
<=2m      33    58  1027.0   31.1  0.32   2.02
2-5m      21    48   775.0   36.9  0.44   1.79
5-10m     19    53   711.0   37.4  0.35   1.73
10-20m    18    44   622.0   34.5  0.26   1.70
20-30m     5    80   706.0  141.2  1.30  69.88
```

### by weekday
```
            n  win%    net$   avg$  avgR    PF
weekday                                       
Friday     18    56   668.0   37.1  0.45  1.86
Monday     16    62  1887.0  118.0  0.97  5.92
Thursday   16    50    -2.0   -0.1  0.15  1.00
Tuesday    25    48   746.0   29.8  0.26  1.73
Wednesday  21    52   541.0   25.8  0.25  1.72
```

### lead-up medians, winners (51) vs losers (45)
```
                        winners  losers
day_open_to_entry_pts      8.50    7.25
pre60_move_pts            12.50   12.50
dist_from_day_high_pts    11.00    9.00
dist_from_day_low_pts     15.25   10.00
wait_mins                  4.00    3.90
C                          0.40    0.39
risk_usd                 113.75  105.00
target_r                   4.00    4.00
heat_before_1R_ticks      22.00   75.00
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
- date=2026-02-10 | entry_et=10:00 | side=long | level= | kind= | entry=6997.5 | stop=6970.0 | target=7107.5 | risk_ticks=110.0 | target_ticks=440.0 | exit=stop | exit_et=13:52 | mins_in_trade=232.0 | qty=1 | pnl=-140.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=110.0 | mfe_ticks=36.0 | heat_before_1R_ticks=140.0 | clean_entry=False | max_fav_by_close_ticks=36.0 | close_vs_entry_ticks=-134.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-111.0 | better_entry_30m_ticks=41.0 | best_exit_before_stop_ticks=36.0 | best_exit_et=10:31 | exit_capture_pct=-308.0 | next_level=4H 02-09 14:00 high | next_level_ticks=12.0 | trade=2026-02-10 10:00 long | trigger_et=10:00 | limit_placed_et=10:00 | fill_et=10:00 | wait_mins=0.0 | C=0.51 | swing=6996.5 | S=27.5 | str_h1=-0.2 | str_h2=0.25 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.41 | str_k1=1.0 | str_k2=-0.75 | str_k3=-0.46 | tp_level= | tp_index= | exit_price=6969.75 | risk_usd=137.5 | target_r=4.0 | r_result=-1.02 | mfe_r=0.33 | mae_r=1.0 | giveback_r=1.34 | day_open_to_entry_pts=7.75 | pre60_move_pts=13.0 | dist_from_day_high_pts=4.75 | dist_from_day_low_pts=22.5 | after60_move_pts=12.5 | target_hit_after_exit=False
- date=2026-07-31 | entry_et=09:37 | side=long | level= | kind= | entry=7506.5 | stop=7479.0 | target=7616.5 | risk_ticks=110.0 | target_ticks=440.0 | exit=stop | exit_et=09:45 | mins_in_trade=7.9 | qty=1 | pnl=-140.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=112.0 | mfe_ticks=11.0 | heat_before_1R_ticks=316.0 | clean_entry=False | max_fav_by_close_ticks=138.0 | close_vs_entry_ticks=125.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-111.0 | better_entry_30m_ticks=260.0 | best_exit_before_stop_ticks=11.0 | best_exit_et=09:38 | exit_capture_pct=-1009.0 | next_level=4H 07-30 22:00 high | next_level_ticks=17.0 | trade=2026-07-31 09:37 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:37 | wait_mins=2.8 | C=0.37 | swing=7511.5 | S=27.5 | str_h1=0.0 | str_h2=0.66 | str_h3=0.38 | str_l1=0.5 | str_l2=1.0 | str_l3=-0.17 | str_k1=1.0 | str_k2=-0.77 | str_k3=-0.41 | tp_level= | tp_index= | exit_price=7478.75 | risk_usd=137.5 | target_r=4.0 | r_result=-1.02 | mfe_r=0.1 | mae_r=1.02 | giveback_r=1.11 | day_open_to_entry_pts=7.5 | pre60_move_pts=26.25 | dist_from_day_high_pts=9.0 | dist_from_day_low_pts=8.75 | after60_move_pts=3.75 | target_hit_after_exit=False
- date=2026-10-15 | entry_et=10:00 | side=short | level= | kind= | entry=7728.5 | stop=7756.0 | target=7618.5 | risk_ticks=110.0 | target_ticks=440.0 | exit=stop | exit_et=10:38 | mins_in_trade=38.8 | qty=1 | pnl=-140.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=112.0 | mfe_ticks=4.0 | heat_before_1R_ticks=293.0 | clean_entry=False | max_fav_by_close_ticks=4.0 | close_vs_entry_ticks=-259.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-111.0 | better_entry_30m_ticks=99.0 | best_exit_before_stop_ticks=4.0 | best_exit_et=10:00 | exit_capture_pct=-2775.0 | next_level=4H 10-15 06:00 low | next_level_ticks=45.0 | trade=2026-10-15 10:00 short | trigger_et=09:55 | limit_placed_et=09:55 | fill_et=10:00 | wait_mins=5.1 | C=0.52 | swing=7728.75 | S=27.5 | str_h1=0.2 | str_h2=0.74 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.31 | str_k1=1.0 | str_k2=-0.99 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7756.25 | risk_usd=137.5 | target_r=4.0 | r_result=-1.02 | mfe_r=0.04 | mae_r=1.02 | giveback_r=1.05 | day_open_to_entry_pts=7.25 | pre60_move_pts=26.25 | dist_from_day_high_pts=19.25 | dist_from_day_low_pts=11.25 | after60_move_pts=3.25 | target_hit_after_exit=False

## v7_buffer__own

92 trades, net $2,845, win 51%, PF 1.78, avg R 0.30

### by exit
```
          n  win%    net$   avg$  avgR    PF
exit                                        
flatten  56    70  3166.0   56.5  0.53  6.73
stop     29     3 -2966.0 -102.3 -0.96  0.05
target    7   100  2645.0  377.9  3.70   inf
```

### by hour
```
       n  win%    net$  avg$  avgR    PF
hour                                    
09    32    44  1311.0  41.0  0.42  1.68
10    35    63  1001.0  28.6  0.27  1.81
11     2     0  -164.0 -82.1 -0.86  0.00
13     3    33   183.0  61.0  0.65  2.23
14    18    50   512.0  28.4  0.26  4.20
15     2    50     3.0   1.6  0.02  1.42
```

### by side
```
        n  win%    net$  avg$  avgR    PF
side                                     
long   50    54  1549.0  31.0  0.30  1.77
short  42    48  1296.0  30.9  0.31  1.79
```

### by C_tercile
```
            n  win%    net$  avg$  avgR    PF
C_tercile                                    
low        31    42   577.0  18.6  0.19  1.42
mid        30    60  1028.0  34.3  0.32  2.12
high       31    52  1240.0  40.0  0.40  1.92
```

### by with_day_move
```
                n  win%    net$  avg$  avgR    PF
with_day_move                                    
False           7    14  -102.0 -14.5 -0.15  0.51
True           85    54  2947.0  34.7  0.34  1.85
```

### by wait_bin
```
           n  win%   net$   avg$  avgR     PF
wait_bin                                     
<=2m      31    55  886.0   28.6  0.28   1.88
2-5m      21    43  196.0    9.4  0.18   1.16
5-10m     18    61  778.0   43.2  0.39   2.16
10-20m    17    35  220.0   12.9  0.13   1.28
20-30m     5    80  765.0  153.0  1.27  75.61
```

### by weekday
```
            n  win%    net$  avg$  avgR    PF
weekday                                      
Friday     18    50   410.0  22.8  0.34  1.48
Monday     16    56  1090.0  68.2  0.59  2.93
Thursday   15    47   144.0   9.6  0.10  1.20
Tuesday    24    50   730.0  30.4  0.27  1.85
Wednesday  19    53   472.0  24.8  0.24  1.71
```

### lead-up medians, winners (47) vs losers (45)
```
                        winners  losers
day_open_to_entry_pts      8.75    6.75
pre60_move_pts            11.50   13.00
dist_from_day_high_pts    10.25    9.00
dist_from_day_low_pts     13.75   10.50
wait_mins                  4.10    3.50
C                          0.40    0.39
risk_usd                 108.75  101.25
target_r                   4.00    4.00
heat_before_1R_ticks      25.00   75.00
```

### best 5 trades
- date=2026-08-03 | entry_et=09:40 | side=long | level= | kind= | entry=7565.0 | stop=7551.25 | target=7620.0 | risk_ticks=55.0 | target_ticks=220.0 | exit=target | exit_et=13:22 | mins_in_trade=222.1 | qty=2 | pnl=532.0 | partial_qty=1 | partial_pnl=258.5 | mae_ticks=16.0 | mfe_ticks=221.0 | heat_before_1R_ticks=16.0 | clean_entry=False | max_fav_by_close_ticks=291.0 | close_vs_entry_ticks=256.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=214.0 | better_entry_30m_ticks=16.0 | best_exit_before_stop_ticks=291.0 | best_exit_et=15:02 | exit_capture_pct=74.0 | next_level=4H 08-03 02:00 high | next_level_ticks=4.0 | trade=2026-08-03 09:40 long | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:40 | wait_mins=0.3 | C=0.49 | swing=7566.25 | S=13.75 | str_h1=-0.2 | str_h2=0.46 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.39 | str_k1=1.0 | str_k2=-0.84 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7620.0 | risk_usd=137.5 | target_r=4.0 | r_result=3.87 | mfe_r=4.02 | mae_r=0.29 | giveback_r=0.13 | day_open_to_entry_pts=18.75 | pre60_move_pts=7.0 | dist_from_day_high_pts=6.0 | dist_from_day_low_pts=22.25 | after60_move_pts=15.0 | target_hit_after_exit=
- date=2026-08-11 | entry_et=10:00 | side=short | level= | kind= | entry=7785.5 | stop=7797.25 | target=7738.5 | risk_ticks=47.0 | target_ticks=188.0 | exit=target | exit_et=14:29 | mins_in_trade=269.1 | qty=2 | pnl=454.5 | partial_qty=1 | partial_pnl=221.0 | mae_ticks=6.0 | mfe_ticks=190.0 | heat_before_1R_ticks=6.0 | clean_entry=False | max_fav_by_close_ticks=190.0 | close_vs_entry_ticks=144.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=183.0 | better_entry_30m_ticks=6.0 | best_exit_before_stop_ticks=190.0 | best_exit_et=14:29 | exit_capture_pct=96.0 | next_level=4H 08-11 02:00 high | next_level_ticks=4.0 | trade=2026-08-11 10:00 short | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=10:00 | wait_mins=25.9 | C=0.3 | swing=7785.25 | S=11.75 | str_h1=-0.2 | str_h2=-0.82 | str_h3=0.02 | str_l1=0.5 | str_l2=1.0 | str_l3=0.36 | str_k1=1.0 | str_k2=-0.03 | str_k3=-0.4 | tp_level= | tp_index= | exit_price=7738.5 | risk_usd=117.5 | target_r=4.0 | r_result=3.87 | mfe_r=4.04 | mae_r=0.13 | giveback_r=0.15 | day_open_to_entry_pts=6.25 | pre60_move_pts=8.5 | dist_from_day_high_pts=7.0 | dist_from_day_low_pts=13.75 | after60_move_pts=-2.0 | target_hit_after_exit=
- date=2026-09-21 | entry_et=10:05 | side=long | level= | kind= | entry=7770.25 | stop=7761.0 | target=7807.25 | risk_ticks=37.0 | target_ticks=148.0 | exit=target | exit_et=11:45 | mins_in_trade=100.3 | qty=2 | pnl=357.0 | partial_qty=1 | partial_pnl=173.5 | mae_ticks=10.0 | mfe_ticks=149.0 | heat_before_1R_ticks=10.0 | clean_entry=False | max_fav_by_close_ticks=308.0 | close_vs_entry_ticks=259.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=144.0 | better_entry_30m_ticks=10.0 | best_exit_before_stop_ticks=308.0 | best_exit_et=15:39 | exit_capture_pct=47.0 | next_level=4H 09-21 06:00 high | next_level_ticks=19.0 | trade=2026-09-21 10:05 long | trigger_et=09:55 | limit_placed_et=09:55 | fill_et=10:05 | wait_mins=10.4 | C=0.3 | swing=7771.25 | S=9.25 | str_h1=-0.2 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.65 | str_k1=0.0 | str_k2=-0.98 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7807.25 | risk_usd=92.5 | target_r=4.0 | r_result=3.86 | mfe_r=4.03 | mae_r=0.27 | giveback_r=0.14 | day_open_to_entry_pts=9.75 | pre60_move_pts=11.0 | dist_from_day_high_pts=5.75 | dist_from_day_low_pts=12.0 | after60_move_pts=17.5 | target_hit_after_exit=
- date=2026-10-30 | entry_et=09:39 | side=short | level= | kind= | entry=7662.25 | stop=7679.75 | target=7592.25 | risk_ticks=70.0 | target_ticks=280.0 | exit=target | exit_et=13:53 | mins_in_trade=254.6 | qty=1 | pnl=348.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=30.0 | mfe_ticks=281.0 | heat_before_1R_ticks=30.0 | clean_entry=False | max_fav_by_close_ticks=416.0 | close_vs_entry_ticks=190.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=280.0 | better_entry_30m_ticks=30.0 | best_exit_before_stop_ticks=416.0 | best_exit_et=14:52 | exit_capture_pct=67.0 | next_level= | next_level_ticks= | trade=2026-10-30 09:39 short | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:39 | wait_mins=4.1 | C=0.56 | swing=7664.0 | S=17.5 | str_h1=0.6 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.87 | str_k1=1.0 | str_k2=-0.97 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7592.25 | risk_usd=87.5 | target_r=4.0 | r_result=3.98 | mfe_r=4.01 | mae_r=0.43 | giveback_r=0.01 | day_open_to_entry_pts=7.25 | pre60_move_pts=18.0 | dist_from_day_high_pts=7.75 | dist_from_day_low_pts=12.5 | after60_move_pts=34.0 | target_hit_after_exit=
- date=2026-02-12 | entry_et=09:51 | side=short | level= | kind= | entry=6976.5 | stop=6993.5 | target=6908.5 | risk_ticks=68.0 | target_ticks=272.0 | exit=target | exit_et=11:07 | mins_in_trade=75.7 | qty=1 | pnl=338.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=10.0 | mfe_ticks=273.0 | heat_before_1R_ticks=10.0 | clean_entry=False | max_fav_by_close_ticks=538.0 | close_vs_entry_ticks=484.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=272.0 | better_entry_30m_ticks=10.0 | best_exit_before_stop_ticks=538.0 | best_exit_et=15:51 | exit_capture_pct=51.0 | next_level=4H 02-12 02:00 low | next_level_ticks=7.0 | trade=2026-02-12 09:51 short | trigger_et=09:50 | limit_placed_et=09:50 | fill_et=09:51 | wait_mins=1.4 | C=0.38 | swing=6973.5 | S=17.0 | str_h1=0.6 | str_h2=-0.57 | str_h3=-0.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.36 | str_k1=1.0 | str_k2=-0.02 | str_k3=-0.46 | tp_level= | tp_index= | exit_price=6908.5 | risk_usd=85.0 | target_r=4.0 | r_result=3.98 | mfe_r=4.01 | mae_r=0.15 | giveback_r=0.01 | day_open_to_entry_pts=5.0 | pre60_move_pts=12.5 | dist_from_day_high_pts=16.25 | dist_from_day_low_pts=7.0 | after60_move_pts=36.75 | target_hit_after_exit=

### worst 5 trades
- date=2026-07-31 | entry_et=09:37 | side=long | level= | kind= | entry=7506.5 | stop=7477.5 | target=7622.5 | risk_ticks=116.0 | target_ticks=464.0 | exit=stop | exit_et=09:46 | mins_in_trade=8.5 | qty=1 | pnl=-147.75 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=116.0 | mfe_ticks=11.0 | heat_before_1R_ticks=316.0 | clean_entry=False | max_fav_by_close_ticks=138.0 | close_vs_entry_ticks=125.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-117.0 | better_entry_30m_ticks=260.0 | best_exit_before_stop_ticks=11.0 | best_exit_et=09:38 | exit_capture_pct=-1064.0 | next_level=4H 07-30 22:00 high | next_level_ticks=17.0 | trade=2026-07-31 09:37 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:37 | wait_mins=2.8 | C=0.37 | swing=7511.5 | S=29.0 | str_h1=0.0 | str_h2=0.66 | str_h3=0.38 | str_l1=0.5 | str_l2=1.0 | str_l3=-0.17 | str_k1=1.0 | str_k2=-0.77 | str_k3=-0.42 | tp_level= | tp_index= | exit_price=7477.25 | risk_usd=145.0 | target_r=4.0 | r_result=-1.02 | mfe_r=0.09 | mae_r=1.0 | giveback_r=1.1 | day_open_to_entry_pts=7.5 | pre60_move_pts=26.25 | dist_from_day_high_pts=9.0 | dist_from_day_low_pts=8.75 | after60_move_pts=5.25 | target_hit_after_exit=False
- date=2026-10-15 | entry_et=10:00 | side=short | level= | kind= | entry=7728.5 | stop=7757.5 | target=7612.5 | risk_ticks=116.0 | target_ticks=464.0 | exit=stop | exit_et=10:41 | mins_in_trade=41.2 | qty=1 | pnl=-147.75 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=116.0 | mfe_ticks=4.0 | heat_before_1R_ticks=293.0 | clean_entry=False | max_fav_by_close_ticks=4.0 | close_vs_entry_ticks=-259.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-117.0 | better_entry_30m_ticks=99.0 | best_exit_before_stop_ticks=4.0 | best_exit_et=10:00 | exit_capture_pct=-2925.0 | next_level=4H 10-15 06:00 low | next_level_ticks=45.0 | trade=2026-10-15 10:00 short | trigger_et=09:55 | limit_placed_et=09:55 | fill_et=10:00 | wait_mins=5.1 | C=0.52 | swing=7728.75 | S=29.0 | str_h1=0.2 | str_h2=0.74 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.31 | str_k1=1.0 | str_k2=-0.99 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7757.75 | risk_usd=145.0 | target_r=4.0 | r_result=-1.02 | mfe_r=0.03 | mae_r=1.0 | giveback_r=1.04 | day_open_to_entry_pts=7.25 | pre60_move_pts=26.25 | dist_from_day_high_pts=19.25 | dist_from_day_low_pts=11.25 | after60_move_pts=1.0 | target_hit_after_exit=False
- date=2026-03-13 | entry_et=09:50 | side=long | level= | kind= | entry=6724.5 | stop=6695.75 | target=6839.5 | risk_ticks=115.0 | target_ticks=460.0 | exit=stop | exit_et=10:17 | mins_in_trade=27.6 | qty=1 | pnl=-146.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=120.0 | mfe_ticks=33.0 | heat_before_1R_ticks=390.0 | clean_entry=False | max_fav_by_close_ticks=33.0 | close_vs_entry_ticks=-362.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-116.0 | better_entry_30m_ticks=133.0 | best_exit_before_stop_ticks=33.0 | best_exit_et=09:54 | exit_capture_pct=-352.0 | next_level=4H 03-12 10:00 high | next_level_ticks=19.0 | trade=2026-03-13 09:50 long | trigger_et=09:45 | limit_placed_et=09:45 | fill_et=09:50 | wait_mins=5.0 | C=0.44 | swing=6725.25 | S=28.75 | str_h1=-0.6 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.39 | str_k1=1.0 | str_k2=-0.99 | str_k3=-0.16 | tp_level= | tp_index= | exit_price=6695.5 | risk_usd=143.75 | target_r=4.0 | r_result=-1.02 | mfe_r=0.29 | mae_r=1.04 | giveback_r=1.3 | day_open_to_entry_pts=18.0 | pre60_move_pts=10.75 | dist_from_day_high_pts=13.0 | dist_from_day_low_pts=21.25 | after60_move_pts=21.0 | target_hit_after_exit=False
- date=2026-04-06 | entry_et=09:36 | side=long | level= | kind= | entry=6629.5 | stop=6620.5 | target=6665.5 | risk_ticks=36.0 | target_ticks=144.0 | exit=stop | exit_et=09:37 | mins_in_trade=0.7 | qty=3 | pnl=-143.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=36.0 | mfe_ticks=0.0 | heat_before_1R_ticks=47.0 | clean_entry=False | max_fav_by_close_ticks=126.0 | close_vs_entry_ticks=69.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-37.0 | better_entry_30m_ticks=47.0 | best_exit_before_stop_ticks=0.0 | best_exit_et=09:36 | exit_capture_pct= | next_level=4H 04-02 18:00 high | next_level_ticks=11.0 | trade=2026-04-06 09:36 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:36 | wait_mins=1.3 | C=0.33 | swing=6635.5 | S=9.0 | str_h1=-0.6 | str_h2=-0.02 | str_h3=0.32 | str_l1=0.5 | str_l2=1.0 | str_l3=0.31 | str_k1=1.0 | str_k2=-0.65 | str_k3=-0.42 | tp_level= | tp_index= | exit_price=6620.25 | risk_usd=135.0 | target_r=4.0 | r_result=-1.06 | mfe_r=0.0 | mae_r=1.0 | giveback_r=1.03 | day_open_to_entry_pts=7.75 | pre60_move_pts=5.0 | dist_from_day_high_pts=12.75 | dist_from_day_low_pts=8.0 | after60_move_pts=40.75 | target_hit_after_exit=False
- date=2025-12-26 | entry_et=10:17 | side=short | level= | kind= | entry=6977.5 | stop=6982.5 | target=6959.5 | risk_ticks=20.0 | target_ticks=72.0 | exit=stop | exit_et=10:20 | mins_in_trade=3.3 | qty=5 | pnl=-138.75 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=20.0 | mfe_ticks=-0.0 | heat_before_1R_ticks=37.0 | clean_entry=False | max_fav_by_close_ticks=34.0 | close_vs_entry_ticks=-1.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-21.0 | better_entry_30m_ticks=37.0 | best_exit_before_stop_ticks=0.0 | best_exit_et=10:17 | exit_capture_pct= | next_level=4H 12-26 06:00 low | next_level_ticks=8.0 | trade=2025-12-26 10:17 short | trigger_et=10:15 | limit_placed_et=10:15 | fill_et=10:17 | wait_mins=2.2 | C=0.36 | swing=6979.0 | S=5.0 | str_h1=0.2 | str_h2=-0.23 | str_h3=0.38 | str_l1=0.5 | str_l2=1.0 | str_l3=0.2 | str_k1=1.0 | str_k2=-0.8 | str_k3=-0.35 | tp_level=6959.5 | tp_index=0.0 | exit_price=6982.75 | risk_usd=125.0 | target_r=3.6 | r_result=-1.11 | mfe_r=-0.0 | mae_r=1.0 | giveback_r=1.05 | day_open_to_entry_pts=6.0 | pre60_move_pts=7.75 | dist_from_day_high_pts=16.5 | dist_from_day_low_pts=4.5 | after60_move_pts=8.75 | target_hit_after_exit=False

## v7_deep100__own

57 trades, net $130, win 40%, PF 1.04, avg R 0.04

### by exit
```
          n  win%    net$   avg$  avgR    PF
exit                                        
flatten  26    73  1622.0   62.4  0.61  8.15
stop     27     0 -3194.0 -118.3 -1.05  0.00
target    4   100  1701.0  425.2  3.74   inf
```

### by hour
```
       n  win%   net$   avg$  avgR    PF
hour                                    
09    14    43  582.0   41.6  0.31  1.64
10    28    39 -490.0  -17.5 -0.09  0.73
11     2     0 -271.0 -135.4 -1.03  0.00
13     2    50  -56.0  -27.8 -0.23  0.50
14     9    56  530.0   58.9  0.48  5.62
15     2     0 -167.0  -83.4 -0.65  0.00
```

### by side
```
        n  win%   net$  avg$  avgR    PF
side                                    
long   31    35 -393.0 -12.7 -0.13  0.81
short  26    46  522.0  20.1  0.24  1.38
```

### by C_tercile
```
            n  win%   net$  avg$  avgR    PF
C_tercile                                   
low        19    42 -172.0  -9.1 -0.05  0.85
mid        19    37  534.0  28.1  0.28  1.44
high       19    42 -232.0 -12.2 -0.11  0.78
```

### by with_day_move
```
                n  win%   net$  avg$  avgR    PF
with_day_move                                   
False          17    47  708.0  41.7  0.42  1.92
True           40    38 -579.0 -14.5 -0.12  0.78
```

### by wait_bin
```
           n  win%   net$  avg$  avgR    PF
wait_bin                                   
<=2m       7    71  444.0  63.5  0.48  3.61
2-5m       7    57 -124.0 -17.8 -0.11  0.64
5-10m     18    22 -354.0 -19.7 -0.26  0.75
10-20m    14    36   31.0   2.2  0.07  1.03
20-30m    11    45  132.0  12.0  0.32  1.27
```

### by weekday
```
            n  win%   net$  avg$  avgR    PF
weekday                                     
Friday     11    36   50.0   4.5  0.00  1.09
Monday     10    30 -446.0 -44.6 -0.34  0.40
Thursday   11    45 -164.0 -14.9 -0.13  0.76
Tuesday    11    55  414.0  37.6  0.32  1.72
Wednesday  14    36  276.0  19.7  0.26  1.33
```

### lead-up medians, winners (23) vs losers (34)
```
                        winners  losers
day_open_to_entry_pts      4.00    2.38
pre60_move_pts            11.00   14.00
dist_from_day_high_pts    13.50   13.25
dist_from_day_low_pts     16.50   13.00
wait_mins                  7.50    9.25
C                          0.39    0.39
risk_usd                 103.75  109.38
target_r                   4.00    4.00
heat_before_1R_ticks      28.00   71.50
```

### best 5 trades
- date=2026-11-17 | entry_et=09:41 | side=short | level= | kind= | entry=7428.25 | stop=7456.5 | target=7315.25 | risk_ticks=113.0 | target_ticks=452.0 | exit=target | exit_et=10:51 | mins_in_trade=70.1 | qty=1 | pnl=563.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=35.0 | mfe_ticks=454.0 | heat_before_1R_ticks=35.0 | clean_entry=False | max_fav_by_close_ticks=481.0 | close_vs_entry_ticks=356.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=False | exit_ticks=452.0 | better_entry_30m_ticks=35.0 | best_exit_before_stop_ticks=481.0 | best_exit_et=10:54 | exit_capture_pct=94.0 | next_level=4H 11-16 10:00 low | next_level_ticks=7.0 | trade=2026-11-17 09:41 short | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:41 | wait_mins=6.5 | C=0.39 | swing=7421.25 | S=28.25 | str_h1=0.2 | str_h2=0.31 | str_h3=0.17 | str_l1=0.5 | str_l2=1.0 | str_l3=0.05 | str_k1=1.0 | str_k2=-0.34 | str_k3=-0.25 | tp_level= | tp_index= | exit_price=7315.25 | risk_usd=141.25 | target_r=4.0 | r_result=3.99 | mfe_r=4.02 | mae_r=0.31 | giveback_r=0.02 | day_open_to_entry_pts=-4.75 | pre60_move_pts=11.5 | dist_from_day_high_pts=0.0 | dist_from_day_low_pts=14.75 | after60_move_pts=7.25 | target_hit_after_exit=
- date=2025-12-10 | entry_et=14:27 | side=long | level= | kind= | entry=6855.5 | stop=6846.5 | target=6891.5 | risk_ticks=36.0 | target_ticks=144.0 | exit=target | exit_et=14:54 | mins_in_trade=26.3 | qty=3 | pnl=515.5 | partial_qty=2 | partial_pnl=337.0 | mae_ticks=22.0 | mfe_ticks=145.0 | heat_before_1R_ticks=22.0 | clean_entry=False | max_fav_by_close_ticks=210.0 | close_vs_entry_ticks=173.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=138.67 | better_entry_30m_ticks=22.0 | best_exit_before_stop_ticks=210.0 | best_exit_et=15:34 | exit_capture_pct=66.0 | next_level=4H 12-08 18:00 low | next_level_ticks=14.0 | trade=2025-12-10 14:27 long | trigger_et=14:10 | limit_placed_et=14:10 | fill_et=14:27 | wait_mins=17.9 | C=0.37 | swing=6860.0 | S=9.0 | str_h1=0.2 | str_h2=-0.41 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.28 | str_k1=1.0 | str_k2=-0.82 | str_k3=-0.46 | tp_level= | tp_index= | exit_price=6891.5 | risk_usd=135.0 | target_r=4.0 | r_result=3.82 | mfe_r=4.03 | mae_r=0.61 | giveback_r=0.18 | day_open_to_entry_pts=12.0 | pre60_move_pts=14.0 | dist_from_day_high_pts=19.75 | dist_from_day_low_pts=24.75 | after60_move_pts=16.5 | target_hit_after_exit=
- date=2026-03-13 | entry_et=10:27 | side=short | level= | kind= | entry=6705.0 | stop=6725.75 | target=6640.0 | risk_ticks=83.0 | target_ticks=260.0 | exit=target | exit_et=13:49 | mins_in_trade=202.2 | qty=1 | pnl=323.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=46.0 | mfe_ticks=261.0 | heat_before_1R_ticks=46.0 | clean_entry=False | max_fav_by_close_ticks=312.0 | close_vs_entry_ticks=284.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=260.0 | better_entry_30m_ticks=46.0 | best_exit_before_stop_ticks=312.0 | best_exit_et=15:43 | exit_capture_pct=83.0 | next_level=4H 03-12 06:00 low | next_level_ticks=32.0 | trade=2026-03-13 10:27 short | trigger_et=10:20 | limit_placed_et=10:20 | fill_et=10:27 | wait_mins=7.5 | C=0.32 | swing=6697.75 | S=20.75 | str_h1=0.6 | str_h2=-1.0 | str_h3=-0.15 | str_l1=0.5 | str_l2=1.0 | str_l3=0.23 | str_k1=1.0 | str_k2=0.14 | str_k3=-0.35 | tp_level=6640.0 | tp_index=0.0 | exit_price=6640.0 | risk_usd=103.75 | target_r=3.13 | r_result=3.12 | mfe_r=3.14 | mae_r=0.55 | giveback_r=0.01 | day_open_to_entry_pts=1.5 | pre60_move_pts=13.5 | dist_from_day_high_pts=32.5 | dist_from_day_low_pts=13.75 | after60_move_pts=5.5 | target_hit_after_exit=
- date=2026-05-14 | entry_et=09:52 | side=long | level= | kind= | entry=7496.25 | stop=7482.75 | target=7550.25 | risk_ticks=54.0 | target_ticks=216.0 | exit=flatten | exit_et=15:15 | mins_in_trade=323.0 | qty=2 | pnl=314.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=42.0 | mfe_ticks=175.0 | heat_before_1R_ticks=42.0 | clean_entry=False | max_fav_by_close_ticks=175.0 | close_vs_entry_ticks=120.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=127.0 | better_entry_30m_ticks=42.0 | best_exit_before_stop_ticks=175.0 | best_exit_et=12:06 | exit_capture_pct=73.0 | next_level= | next_level_ticks= | trade=2026-05-14 09:52 long | trigger_et=09:50 | limit_placed_et=09:50 | fill_et=09:52 | wait_mins=2.0 | C=0.37 | swing=7499.25 | S=13.5 | str_h1=0.4 | str_h2=0.29 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.48 | str_k1=0.0 | str_k2=-0.88 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7528.0 | risk_usd=135.0 | target_r=4.0 | r_result=2.33 | mfe_r=3.24 | mae_r=0.78 | giveback_r=0.89 | day_open_to_entry_pts=15.25 | pre60_move_pts=9.75 | dist_from_day_high_pts=7.0 | dist_from_day_low_pts=16.5 | after60_move_pts=3.25 | target_hit_after_exit=
- date=2026-11-18 | entry_et=10:00 | side=short | level= | kind= | entry=7376.75 | stop=7391.5 | target=7316.75 | risk_ticks=59.0 | target_ticks=240.0 | exit=target | exit_et=11:18 | mins_in_trade=78.1 | qty=1 | pnl=298.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=44.0 | mfe_ticks=241.0 | heat_before_1R_ticks=44.0 | clean_entry=False | max_fav_by_close_ticks=286.0 | close_vs_entry_ticks=112.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=False | exit_ticks=240.0 | better_entry_30m_ticks=44.0 | best_exit_before_stop_ticks=286.0 | best_exit_et=11:21 | exit_capture_pct=84.0 | next_level=4H 11-18 02:00 low | next_level_ticks=23.0 | trade=2026-11-18 10:00 short | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=10:00 | wait_mins=20.1 | C=0.37 | swing=7362.25 | S=14.75 | str_h1=-0.2 | str_h2=-0.12 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.07 | str_k1=1.0 | str_k2=-0.79 | str_k3=0.16 | tp_level=7316.75 | tp_index=0.0 | exit_price=7316.75 | risk_usd=73.75 | target_r=4.07 | r_result=4.05 | mfe_r=4.08 | mae_r=0.75 | giveback_r=0.02 | day_open_to_entry_pts=-5.25 | pre60_move_pts=29.0 | dist_from_day_high_pts=12.0 | dist_from_day_low_pts=53.5 | after60_move_pts=11.5 | target_hit_after_exit=

### worst 5 trades
- date=2025-12-02 | entry_et=11:10 | side=long | level= | kind= | entry=6850.5 | stop=6836.5 | target=6906.5 | risk_ticks=56.0 | target_ticks=224.0 | exit=stop | exit_et=11:19 | mins_in_trade=9.4 | qty=2 | pnl=-145.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=57.0 | mfe_ticks=13.0 | heat_before_1R_ticks=130.0 | clean_entry=False | max_fav_by_close_ticks=13.0 | close_vs_entry_ticks=-41.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-57.0 | better_entry_30m_ticks=130.0 | best_exit_before_stop_ticks=13.0 | best_exit_et=11:10 | exit_capture_pct=-438.0 | next_level=4H 12-01 14:00 high | next_level_ticks=15.0 | trade=2025-12-02 11:10 long | trigger_et=10:50 | limit_placed_et=10:50 | fill_et=11:10 | wait_mins=20.0 | C=0.49 | swing=6857.75 | S=14.0 | str_h1=0.2 | str_h2=0.71 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.57 | str_k1=1.0 | str_k2=-0.97 | str_k3=-0.35 | tp_level= | tp_index= | exit_price=6836.25 | risk_usd=140.0 | target_r=4.0 | r_result=-1.04 | mfe_r=0.23 | mae_r=1.02 | giveback_r=1.25 | day_open_to_entry_pts=6.25 | pre60_move_pts=12.25 | dist_from_day_high_pts=13.0 | dist_from_day_low_pts=17.25 | after60_move_pts=11.0 | target_hit_after_exit=False
- date=2026-05-21 | entry_et=09:52 | side=short | level= | kind= | entry=7423.0 | stop=7437.0 | target=7380.75 | risk_ticks=56.0 | target_ticks=169.0 | exit=stop | exit_et=09:55 | mins_in_trade=3.1 | qty=2 | pnl=-145.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=56.0 | mfe_ticks=4.0 | heat_before_1R_ticks=83.0 | clean_entry=False | max_fav_by_close_ticks=58.0 | close_vs_entry_ticks=-150.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-57.0 | better_entry_30m_ticks=83.0 | best_exit_before_stop_ticks=4.0 | best_exit_et=09:52 | exit_capture_pct=-1425.0 | next_level=4H 05-20 06:00 high | next_level_ticks=27.0 | trade=2026-05-21 09:52 short | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:52 | wait_mins=12.0 | C=0.37 | swing=7415.0 | S=14.0 | str_h1=-0.8 | str_h2=0.68 | str_h3=0.4 | str_l1=0.5 | str_l2=1.0 | str_l3=0.28 | str_k1=1.0 | str_k2=-0.79 | str_k3=-0.36 | tp_level=7380.75 | tp_index=0.0 | exit_price=7437.25 | risk_usd=140.0 | target_r=3.02 | r_result=-1.04 | mfe_r=0.07 | mae_r=1.0 | giveback_r=1.09 | day_open_to_entry_pts=0.75 | pre60_move_pts=16.75 | dist_from_day_high_pts=1.5 | dist_from_day_low_pts=12.5 | after60_move_pts=25.75 | target_hit_after_exit=False
- date=2026-07-13 | entry_et=09:45 | side=long | level= | kind= | entry=7594.5 | stop=7585.5 | target=7628.75 | risk_ticks=36.0 | target_ticks=137.0 | exit=stop | exit_et=10:16 | mins_in_trade=30.9 | qty=3 | pnl=-143.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=49.0 | mfe_ticks=64.0 | heat_before_1R_ticks=17.0 | clean_entry=False | max_fav_by_close_ticks=64.0 | close_vs_entry_ticks=-128.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=False | exit_ticks=-37.0 | better_entry_30m_ticks=17.0 | best_exit_before_stop_ticks=64.0 | best_exit_et=10:00 | exit_capture_pct=-58.0 | next_level=4H 07-13 02:00 high | next_level_ticks=37.0 | trade=2026-07-13 09:45 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:45 | wait_mins=10.8 | C=0.39 | swing=7604.5 | S=9.0 | str_h1=0.6 | str_h2=-0.68 | str_h3=0.29 | str_l1=0.5 | str_l2=1.0 | str_l3=0.45 | str_k1=1.0 | str_k2=-0.59 | str_k3=-0.33 | tp_level=7628.75 | tp_index=0.0 | exit_price=7585.25 | risk_usd=135.0 | target_r=3.81 | r_result=-1.06 | mfe_r=1.78 | mae_r=1.36 | giveback_r=2.81 | day_open_to_entry_pts=-1.0 | pre60_move_pts=17.25 | dist_from_day_high_pts=15.25 | dist_from_day_low_pts=0.0 | after60_move_pts=18.5 | target_hit_after_exit=False
- date=2026-05-18 | entry_et=15:01 | side=short | level= | kind= | entry=7387.25 | stop=7415.25 | target=7275.25 | risk_ticks=112.0 | target_ticks=448.0 | exit=stop | exit_et=15:01 | mins_in_trade=0.5 | qty=1 | pnl=-142.75 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=112.0 | mfe_ticks=5.0 | heat_before_1R_ticks=162.0 | clean_entry=False | max_fav_by_close_ticks=5.0 | close_vs_entry_ticks=-151.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-113.0 | better_entry_30m_ticks=133.0 | best_exit_before_stop_ticks=5.0 | best_exit_et=15:01 | exit_capture_pct=-2260.0 | next_level=4H 05-18 10:00 low | next_level_ticks=22.0 | trade=2026-05-18 15:01 short | trigger_et=14:50 | limit_placed_et=14:50 | fill_et=15:01 | wait_mins=11.4 | C=0.34 | swing=7381.75 | S=28.0 | str_h1=0.2 | str_h2=-0.22 | str_h3=0.45 | str_l1=0.5 | str_l2=1.0 | str_l3=0.03 | str_k1=1.0 | str_k2=-0.9 | str_k3=-0.49 | tp_level= | tp_index= | exit_price=7415.5 | risk_usd=140.0 | target_r=4.0 | r_result=-1.02 | mfe_r=0.04 | mae_r=1.0 | giveback_r=1.05 | day_open_to_entry_pts=51.25 | pre60_move_pts=30.75 | dist_from_day_high_pts=67.0 | dist_from_day_low_pts=13.75 | after60_move_pts=29.0 | target_hit_after_exit=False
- date=2025-12-26 | entry_et=10:20 | side=short | level= | kind= | entry=6980.75 | stop=6983.25 | target=6967.0 | risk_ticks=10.0 | target_ticks=55.0 | exit=stop | exit_et=10:20 | mins_in_trade=0.3 | qty=9 | pnl=-137.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=10.0 | mfe_ticks=-1.0 | heat_before_1R_ticks=24.0 | clean_entry=False | max_fav_by_close_ticks=47.0 | close_vs_entry_ticks=12.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-11.0 | better_entry_30m_ticks=24.0 | best_exit_before_stop_ticks=0.0 | best_exit_et=10:20 | exit_capture_pct= | next_level=4H 12-25 18:00 low | next_level_ticks=5.0 | trade=2025-12-26 10:20 short | trigger_et=10:15 | limit_placed_et=10:15 | fill_et=10:20 | wait_mins=5.4 | C=0.36 | swing=6979.0 | S=2.5 | str_h1=0.2 | str_h2=-0.23 | str_h3=0.38 | str_l1=0.5 | str_l2=1.0 | str_l3=0.2 | str_k1=1.0 | str_k2=-0.8 | str_k3=-0.3 | tp_level=6967.0 | tp_index=0.0 | exit_price=6983.5 | risk_usd=112.5 | target_r=5.5 | r_result=-1.22 | mfe_r=-0.1 | mae_r=1.0 | giveback_r=1.0 | day_open_to_entry_pts=2.75 | pre60_move_pts=7.75 | dist_from_day_high_pts=13.25 | dist_from_day_low_pts=7.75 | after60_move_pts=9.5 | target_hit_after_exit=False

## v7_deep75__own

79 trades, net $3,088, win 48%, PF 1.79, avg R 0.38

### by exit
```
          n  win%    net$   avg$  avgR     PF
exit                                         
flatten  39    74  3139.0   80.5  0.73  14.55
stop     31     0 -3685.0 -118.9 -1.05   0.00
target    9   100  3634.0  403.8  3.82    inf
```

### by hour
```
       n  win%    net$  avg$  avgR     PF
hour                                     
09    25    40   623.0  24.9  0.30   1.37
10    37    54  1954.0  52.8  0.49   2.02
11     1     0   -83.0 -82.8 -1.03   0.00
13     2    50   -70.0 -35.2 -0.29   0.40
14    12    50   692.0  57.7  0.55  11.15
15     2    50   -28.0 -14.0 -0.16   0.03
```

### by side
```
        n  win%    net$  avg$  avgR    PF
side                                     
long   44    48  2234.0  50.8  0.45  2.01
short  35    49   854.0  24.4  0.30  1.50
```

### by C_tercile
```
            n  win%    net$  avg$  avgR    PF
C_tercile                                    
low        27    48   755.0  28.0  0.29  1.60
mid        26    42  1019.0  39.2  0.38  1.72
high       26    54  1314.0  50.5  0.49  2.06
```

### by with_day_move
```
                n  win%    net$  avg$  avgR    PF
with_day_move                                    
False          12    42   699.0  58.2  0.58  2.58
True           67    49  2389.0  35.7  0.35  1.69
```

### by wait_bin
```
           n  win%    net$   avg$  avgR    PF
wait_bin                                     
<=2m      15    60   190.0   12.7  0.14  1.30
2-5m      14    43   252.0   18.0  0.22  1.29
5-10m     18    39  -474.0  -26.4 -0.15  0.58
10-20m    21    52  2235.0  106.4  0.94  3.49
20-30m    11    45   886.0   80.5  0.76  3.25
```

### by weekday
```
            n  win%    net$   avg$  avgR    PF
weekday                                       
Friday     14    50   849.0   60.6  0.64  2.28
Monday     15    60  1634.0  108.9  0.95  3.73
Thursday   13    38  -192.0  -14.8 -0.02  0.77
Tuesday    18    50   466.0   25.9  0.22  1.59
Wednesday  19    42   331.0   17.4  0.19  1.32
```

### lead-up medians, winners (38) vs losers (41)
```
                        winners  losers
day_open_to_entry_pts      5.75    4.75
pre60_move_pts            12.00   13.00
dist_from_day_high_pts    11.25   11.50
dist_from_day_low_pts     15.75   11.00
wait_mins                  8.65    6.50
C                          0.40    0.39
risk_usd                 108.75  113.75
target_r                   4.00    4.00
heat_before_1R_ticks      22.50   80.00
```

### best 5 trades
- date=2026-10-19 | entry_et=10:34 | side=long | level= | kind= | entry=7739.25 | stop=7734.75 | target=7766.75 | risk_ticks=18.0 | target_ticks=110.0 | exit=target | exit_et=11:24 | mins_in_trade=50.3 | qty=5 | pnl=657.5 | partial_qty=3 | partial_pnl=385.5 | mae_ticks=2.0 | mfe_ticks=111.0 | heat_before_1R_ticks=2.0 | clean_entry=True | max_fav_by_close_ticks=136.0 | close_vs_entry_ticks=4.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=False | exit_ticks=106.4 | better_entry_30m_ticks=2.0 | best_exit_before_stop_ticks=136.0 | best_exit_et=11:37 | exit_capture_pct=78.0 | next_level=4H 10-18 22:00 low | next_level_ticks=36.0 | trade=2026-10-19 10:34 long | trigger_et=10:15 | limit_placed_et=10:15 | fill_et=10:34 | wait_mins=19.5 | C=0.39 | swing=7752.25 | S=4.5 | str_h1=-0.6 | str_h2=0.61 | str_h3=0.33 | str_l1=0.5 | str_l2=1.0 | str_l3=0.28 | str_k1=1.0 | str_k2=-0.66 | str_k3=-0.11 | tp_level=7766.75 | tp_index=0.0 | exit_price=7766.75 | risk_usd=112.5 | target_r=6.11 | r_result=5.84 | mfe_r=6.17 | mae_r=0.11 | giveback_r=0.26 | day_open_to_entry_pts=-2.25 | pre60_move_pts=11.25 | dist_from_day_high_pts=20.5 | dist_from_day_low_pts=11.75 | after60_move_pts=6.5 | target_hit_after_exit=
- date=2026-08-03 | entry_et=09:43 | side=long | level= | kind= | entry=7561.75 | stop=7552.75 | target=7597.75 | risk_ticks=36.0 | target_ticks=144.0 | exit=target | exit_et=10:23 | mins_in_trade=40.2 | qty=3 | pnl=515.5 | partial_qty=2 | partial_pnl=337.0 | mae_ticks=3.0 | mfe_ticks=145.0 | heat_before_1R_ticks=3.0 | clean_entry=True | max_fav_by_close_ticks=304.0 | close_vs_entry_ticks=269.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=138.67 | better_entry_30m_ticks=3.0 | best_exit_before_stop_ticks=304.0 | best_exit_et=15:02 | exit_capture_pct=46.0 | next_level=4H 08-03 02:00 high | next_level_ticks=17.0 | trade=2026-08-03 09:43 long | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:43 | wait_mins=3.0 | C=0.49 | swing=7566.25 | S=9.0 | str_h1=-0.2 | str_h2=0.46 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.39 | str_k1=1.0 | str_k2=-0.84 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7597.75 | risk_usd=135.0 | target_r=4.0 | r_result=3.82 | mfe_r=4.03 | mae_r=0.08 | giveback_r=0.18 | day_open_to_entry_pts=15.5 | pre60_move_pts=7.0 | dist_from_day_high_pts=9.25 | dist_from_day_low_pts=19.0 | after60_move_pts=10.5 | target_hit_after_exit=
- date=2026-09-21 | entry_et=10:07 | side=long | level= | kind= | entry=7768.75 | stop=7762.5 | target=7793.75 | risk_ticks=25.0 | target_ticks=100.0 | exit=target | exit_et=11:05 | mins_in_trade=58.0 | qty=4 | pnl=479.0 | partial_qty=2 | partial_pnl=232.0 | mae_ticks=4.0 | mfe_ticks=102.0 | heat_before_1R_ticks=4.0 | clean_entry=True | max_fav_by_close_ticks=314.0 | close_vs_entry_ticks=265.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=97.0 | better_entry_30m_ticks=4.0 | best_exit_before_stop_ticks=314.0 | best_exit_et=15:39 | exit_capture_pct=31.0 | next_level=4H 09-21 06:00 high | next_level_ticks=25.0 | trade=2026-09-21 10:07 long | trigger_et=09:55 | limit_placed_et=09:55 | fill_et=10:07 | wait_mins=12.2 | C=0.3 | swing=7771.25 | S=6.25 | str_h1=-0.2 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.65 | str_k1=0.0 | str_k2=-0.98 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7793.75 | risk_usd=125.0 | target_r=4.0 | r_result=3.83 | mfe_r=4.08 | mae_r=0.16 | giveback_r=0.2 | day_open_to_entry_pts=8.25 | pre60_move_pts=11.0 | dist_from_day_high_pts=7.25 | dist_from_day_low_pts=10.5 | after60_move_pts=17.75 | target_hit_after_exit=
- date=2026-10-30 | entry_et=09:58 | side=short | level= | kind= | entry=7666.0 | stop=7678.25 | target=7617.0 | risk_ticks=49.0 | target_ticks=196.0 | exit=target | exit_et=12:48 | mins_in_trade=169.6 | qty=2 | pnl=474.5 | partial_qty=1 | partial_pnl=231.0 | mae_ticks=15.0 | mfe_ticks=197.0 | heat_before_1R_ticks=15.0 | clean_entry=False | max_fav_by_close_ticks=431.0 | close_vs_entry_ticks=205.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=191.0 | better_entry_30m_ticks=15.0 | best_exit_before_stop_ticks=431.0 | best_exit_et=14:52 | exit_capture_pct=44.0 | next_level= | next_level_ticks= | trade=2026-10-30 09:58 short | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:58 | wait_mins=23.7 | C=0.56 | swing=7664.0 | S=12.25 | str_h1=0.6 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.87 | str_k1=1.0 | str_k2=-0.97 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7617.0 | risk_usd=122.5 | target_r=4.0 | r_result=3.87 | mfe_r=4.02 | mae_r=0.31 | giveback_r=0.12 | day_open_to_entry_pts=3.5 | pre60_move_pts=18.0 | dist_from_day_high_pts=4.0 | dist_from_day_low_pts=16.25 | after60_move_pts=16.5 | target_hit_after_exit=
- date=2026-02-24 | entry_et=10:00 | side=long | level= | kind= | entry=6856.25 | stop=6845.25 | target=6902.0 | risk_ticks=44.0 | target_ticks=183.0 | exit=target | exit_et=12:10 | mins_in_trade=130.1 | qty=2 | pnl=442.0 | partial_qty=1 | partial_pnl=214.75 | mae_ticks=30.0 | mfe_ticks=184.0 | heat_before_1R_ticks=30.0 | clean_entry=False | max_fav_by_close_ticks=226.0 | close_vs_entry_ticks=207.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=178.0 | better_entry_30m_ticks=30.0 | best_exit_before_stop_ticks=226.0 | best_exit_et=15:50 | exit_capture_pct=79.0 | next_level=4H 02-23 14:00 high | next_level_ticks=11.0 | trade=2026-02-24 10:00 long | trigger_et=09:45 | limit_placed_et=09:45 | fill_et=10:00 | wait_mins=15.4 | C=0.33 | swing=6866.25 | S=11.0 | str_h1=-0.6 | str_h2=-0.13 | str_h3=0.41 | str_l1=0.5 | str_l2=1.0 | str_l3=0.36 | str_k1=1.0 | str_k2=-0.88 | str_k3=-0.45 | tp_level=6902.0 | tp_index=0.0 | exit_price=6902.0 | risk_usd=110.0 | target_r=4.16 | r_result=4.02 | mfe_r=4.18 | mae_r=0.68 | giveback_r=0.14 | day_open_to_entry_pts=8.75 | pre60_move_pts=11.5 | dist_from_day_high_pts=27.5 | dist_from_day_low_pts=27.75 | after60_move_pts=8.5 | target_hit_after_exit=

### worst 5 trades
- date=2026-05-13 | entry_et=09:42 | side=short | level= | kind= | entry=7418.0 | stop=7446.75 | target=7303.0 | risk_ticks=115.0 | target_ticks=460.0 | exit=stop | exit_et=11:43 | mins_in_trade=120.9 | qty=1 | pnl=-146.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=115.0 | mfe_ticks=76.0 | heat_before_1R_ticks=263.0 | clean_entry=False | max_fav_by_close_ticks=76.0 | close_vs_entry_ticks=-208.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-116.0 | better_entry_30m_ticks=5.0 | best_exit_before_stop_ticks=76.0 | best_exit_et=09:48 | exit_capture_pct=-153.0 | next_level=4H 05-11 18:00 low | next_level_ticks=27.0 | trade=2026-05-13 09:42 short | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:42 | wait_mins=2.8 | C=0.32 | swing=7416.5 | S=28.75 | str_h1=-0.4 | str_h2=-0.03 | str_h3=0.45 | str_l1=0.5 | str_l2=1.0 | str_l3=0.1 | str_k1=1.0 | str_k2=-0.9 | str_k3=-0.49 | tp_level= | tp_index= | exit_price=7447.0 | risk_usd=143.75 | target_r=4.0 | r_result=-1.02 | mfe_r=0.66 | mae_r=1.0 | giveback_r=1.67 | day_open_to_entry_pts=11.25 | pre60_move_pts=6.75 | dist_from_day_high_pts=11.5 | dist_from_day_low_pts=8.5 | after60_move_pts=7.25 | target_hit_after_exit=False
- date=2025-12-11 | entry_et=10:12 | side=short | level= | kind= | entry=6868.5 | stop=6877.5 | target=6834.25 | risk_ticks=36.0 | target_ticks=137.0 | exit=stop | exit_et=10:22 | mins_in_trade=9.4 | qty=3 | pnl=-143.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=36.0 | mfe_ticks=24.0 | heat_before_1R_ticks=65.0 | clean_entry=False | max_fav_by_close_ticks=45.0 | close_vs_entry_ticks=-138.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=False | exit_ticks=-37.0 | better_entry_30m_ticks=65.0 | best_exit_before_stop_ticks=24.0 | best_exit_et=10:16 | exit_capture_pct=-154.0 | next_level=4H 12-10 10:00 high | next_level_ticks=34.0 | trade=2025-12-11 10:12 short | trigger_et=09:50 | limit_placed_et=09:50 | fill_et=10:12 | wait_mins=22.7 | C=0.43 | swing=6862.5 | S=9.0 | str_h1=0.0 | str_h2=0.62 | str_h3=0.02 | str_l1=0.5 | str_l2=1.0 | str_l3=0.36 | str_k1=1.0 | str_k2=-0.04 | str_k3=-0.47 | tp_level=6834.25 | tp_index=0.0 | exit_price=6877.75 | risk_usd=135.0 | target_r=3.81 | r_result=-1.06 | mfe_r=0.67 | mae_r=1.0 | giveback_r=1.69 | day_open_to_entry_pts=-0.5 | pre60_move_pts=13.75 | dist_from_day_high_pts=6.75 | dist_from_day_low_pts=30.5 | after60_move_pts=20.5 | target_hit_after_exit=False
- date=2026-05-26 | entry_et=09:41 | side=short | level= | kind= | entry=7535.5 | stop=7549.0 | target=7481.5 | risk_ticks=54.0 | target_ticks=216.0 | exit=stop | exit_et=10:18 | mins_in_trade=37.0 | qty=2 | pnl=-140.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=54.0 | mfe_ticks=24.0 | heat_before_1R_ticks=79.0 | clean_entry=False | max_fav_by_close_ticks=74.0 | close_vs_entry_ticks=-20.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=False | exit_ticks=-55.0 | better_entry_30m_ticks=52.0 | best_exit_before_stop_ticks=24.0 | best_exit_et=09:53 | exit_capture_pct=-229.0 | next_level=4H 05-25 18:00 low | next_level_ticks=15.0 | trade=2026-05-26 09:41 short | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:41 | wait_mins=6.5 | C=0.4 | swing=7532.25 | S=13.5 | str_h1=-0.2 | str_h2=1.0 | str_h3=0.43 | str_l1=0.5 | str_l2=1.0 | str_l3=0.01 | str_k1=1.0 | str_k2=-0.85 | str_k3=-0.43 | tp_level= | tp_index= | exit_price=7549.25 | risk_usd=135.0 | target_r=4.0 | r_result=-1.04 | mfe_r=0.44 | mae_r=1.0 | giveback_r=1.46 | day_open_to_entry_pts=-1.5 | pre60_move_pts=16.0 | dist_from_day_high_pts=2.75 | dist_from_day_low_pts=10.5 | after60_move_pts=15.25 | target_hit_after_exit=False
- date=2026-09-22 | entry_et=09:45 | side=long | level= | kind= | entry=7838.5 | stop=7833.5 | target=7858.5 | risk_ticks=20.0 | target_ticks=80.0 | exit=stop | exit_et=09:56 | mins_in_trade=11.5 | qty=5 | pnl=-138.75 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=20.0 | mfe_ticks=21.0 | heat_before_1R_ticks=12.0 | clean_entry=False | max_fav_by_close_ticks=33.0 | close_vs_entry_ticks=7.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-21.0 | better_entry_30m_ticks=21.0 | best_exit_before_stop_ticks=21.0 | best_exit_et=09:48 | exit_capture_pct=-100.0 | next_level=4H 09-21 22:00 high | next_level_ticks=4.0 | trade=2026-09-22 09:45 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:45 | wait_mins=10.4 | C=0.57 | swing=7842.75 | S=5.0 | str_h1=-0.2 | str_h2=0.08 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=1.0 | str_k1=1.0 | str_k2=-0.88 | str_k3=-0.4 | tp_level= | tp_index= | exit_price=7833.25 | risk_usd=125.0 | target_r=4.0 | r_result=-1.11 | mfe_r=1.05 | mae_r=1.0 | giveback_r=2.1 | day_open_to_entry_pts=1.5 | pre60_move_pts=5.25 | dist_from_day_high_pts=10.0 | dist_from_day_low_pts=3.0 | after60_move_pts=12.5 | target_hit_after_exit=False
- date=2026-09-30 | entry_et=10:58 | side=long | level= | kind= | entry=7774.5 | stop=7747.5 | target=7882.5 | risk_ticks=108.0 | target_ticks=432.0 | exit=stop | exit_et=14:53 | mins_in_trade=234.9 | qty=1 | pnl=-137.75 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=109.0 | mfe_ticks=23.0 | heat_before_1R_ticks=192.0 | clean_entry=False | max_fav_by_close_ticks=23.0 | close_vs_entry_ticks=-190.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-109.0 | better_entry_30m_ticks=40.0 | best_exit_before_stop_ticks=23.0 | best_exit_et=11:50 | exit_capture_pct=-474.0 | next_level= | next_level_ticks= | trade=2026-09-30 10:58 long | trigger_et=10:55 | limit_placed_et=10:55 | fill_et=10:58 | wait_mins=3.8 | C=0.3 | swing=7779.5 | S=27.0 | str_h1=0.2 | str_h2=0.83 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.52 | str_k1=0.0 | str_k2=-0.94 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7747.25 | risk_usd=135.0 | target_r=4.0 | r_result=-1.02 | mfe_r=0.21 | mae_r=1.01 | giveback_r=1.22 | day_open_to_entry_pts=22.75 | pre60_move_pts=19.25 | dist_from_day_high_pts=7.5 | dist_from_day_low_pts=26.5 | after60_move_pts=8.75 | target_hit_after_exit=False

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

## v7_run8__own

95 trades, net $3,916, win 53%, PF 1.99, avg R 0.41

### by exit
```
          n  win%    net$   avg$  avgR     PF
exit                                         
flatten  55    76  5176.0   94.1  0.87  14.32
stop     39    18 -2153.0  -55.2 -0.42   0.40
target    1   100   893.0  893.0  7.68    inf
```

### by hour
```
       n  win%    net$  avg$  avgR    PF
hour                                    
09    33    48  2102.0  63.7  0.67  2.19
10    38    55  1130.0  29.7  0.27  1.64
11     2     0  -157.0 -78.4 -0.90  0.00
13     4    50   279.0  69.8  0.70  2.97
14    17    59   552.0  32.4  0.33  5.22
15     1   100    11.0  11.0  0.10   inf
```

### by side
```
        n  win%    net$  avg$  avgR    PF
side                                     
long   52    56  2536.0  48.8  0.45  2.23
short  43    49  1380.0  32.1  0.37  1.72
```

### by C_tercile
```
            n  win%    net$  avg$  avgR    PF
C_tercile                                    
low        32    47  1544.0  48.2  0.45  2.09
mid        31    58   725.0  23.4  0.27  1.57
high       32    53  1648.0  51.5  0.52  2.30
```

### by with_day_move
```
                n  win%    net$  avg$  avgR    PF
with_day_move                                    
False           8    25   -11.0  -1.4 -0.05  0.95
True           87    55  3928.0  45.1  0.46  2.04
```

### by wait_bin
```
           n  win%    net$   avg$  avgR     PF
wait_bin                                      
<=2m      31    61  1370.0   44.2  0.45   2.40
2-5m      21    48   705.0   33.6  0.42   1.72
5-10m     20    50   494.0   24.7  0.24   1.45
10-20m    18    39   665.0   37.0  0.30   1.75
20-30m     5    80   682.0  136.4  1.25  67.56
```

### by weekday
```
            n  win%    net$   avg$  avgR    PF
weekday                                       
Friday     19    53   718.0   37.8  0.47  1.79
Monday     15    67  2214.0  147.6  1.21  6.90
Thursday   16    50   114.0    7.2  0.24  1.12
Tuesday    24    46   500.0   20.8  0.19  1.50
Wednesday  21    52   370.0   17.6  0.18  1.49
```

### lead-up medians, winners (50) vs losers (45)
```
                        winners  losers
day_open_to_entry_pts      8.62    6.75
pre60_move_pts            12.50   12.50
dist_from_day_high_pts    11.88    9.00
dist_from_day_low_pts     15.75   10.50
wait_mins                  3.75    5.00
C                          0.39    0.40
risk_usd                 113.12  107.50
target_r                   8.00    8.00
heat_before_1R_ticks      23.50   75.00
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
- date=2026-02-10 | entry_et=10:00 | side=long | level= | kind= | entry=6997.5 | stop=6970.0 | target=7217.5 | risk_ticks=110.0 | target_ticks=880.0 | exit=stop | exit_et=13:52 | mins_in_trade=232.0 | qty=1 | pnl=-140.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=110.0 | mfe_ticks=36.0 | heat_before_1R_ticks=140.0 | clean_entry=False | max_fav_by_close_ticks=36.0 | close_vs_entry_ticks=-134.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-111.0 | better_entry_30m_ticks=41.0 | best_exit_before_stop_ticks=36.0 | best_exit_et=10:31 | exit_capture_pct=-308.0 | next_level=4H 02-09 14:00 high | next_level_ticks=12.0 | trade=2026-02-10 10:00 long | trigger_et=10:00 | limit_placed_et=10:00 | fill_et=10:00 | wait_mins=0.0 | C=0.51 | swing=6996.5 | S=27.5 | str_h1=-0.2 | str_h2=0.25 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.41 | str_k1=1.0 | str_k2=-0.75 | str_k3=-0.46 | tp_level= | tp_index= | exit_price=6969.75 | risk_usd=137.5 | target_r=8.0 | r_result=-1.02 | mfe_r=0.33 | mae_r=1.0 | giveback_r=1.34 | day_open_to_entry_pts=7.75 | pre60_move_pts=13.0 | dist_from_day_high_pts=4.75 | dist_from_day_low_pts=22.5 | after60_move_pts=12.5 | target_hit_after_exit=False
- date=2026-07-31 | entry_et=09:37 | side=long | level= | kind= | entry=7506.5 | stop=7479.0 | target=7726.5 | risk_ticks=110.0 | target_ticks=880.0 | exit=stop | exit_et=09:45 | mins_in_trade=7.9 | qty=1 | pnl=-140.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=112.0 | mfe_ticks=11.0 | heat_before_1R_ticks=316.0 | clean_entry=False | max_fav_by_close_ticks=138.0 | close_vs_entry_ticks=125.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-111.0 | better_entry_30m_ticks=260.0 | best_exit_before_stop_ticks=11.0 | best_exit_et=09:38 | exit_capture_pct=-1009.0 | next_level=4H 07-30 22:00 high | next_level_ticks=17.0 | trade=2026-07-31 09:37 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:37 | wait_mins=2.8 | C=0.37 | swing=7511.5 | S=27.5 | str_h1=0.0 | str_h2=0.66 | str_h3=0.38 | str_l1=0.5 | str_l2=1.0 | str_l3=-0.17 | str_k1=1.0 | str_k2=-0.77 | str_k3=-0.41 | tp_level= | tp_index= | exit_price=7478.75 | risk_usd=137.5 | target_r=8.0 | r_result=-1.02 | mfe_r=0.1 | mae_r=1.02 | giveback_r=1.11 | day_open_to_entry_pts=7.5 | pre60_move_pts=26.25 | dist_from_day_high_pts=9.0 | dist_from_day_low_pts=8.75 | after60_move_pts=3.75 | target_hit_after_exit=False
- date=2026-10-15 | entry_et=10:00 | side=short | level= | kind= | entry=7728.5 | stop=7756.0 | target=7508.5 | risk_ticks=110.0 | target_ticks=880.0 | exit=stop | exit_et=10:38 | mins_in_trade=38.8 | qty=1 | pnl=-140.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=112.0 | mfe_ticks=4.0 | heat_before_1R_ticks=293.0 | clean_entry=False | max_fav_by_close_ticks=4.0 | close_vs_entry_ticks=-259.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-111.0 | better_entry_30m_ticks=99.0 | best_exit_before_stop_ticks=4.0 | best_exit_et=10:00 | exit_capture_pct=-2775.0 | next_level=4H 10-15 06:00 low | next_level_ticks=45.0 | trade=2026-10-15 10:00 short | trigger_et=09:55 | limit_placed_et=09:55 | fill_et=10:00 | wait_mins=5.1 | C=0.52 | swing=7728.75 | S=27.5 | str_h1=0.2 | str_h2=0.74 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.31 | str_k1=1.0 | str_k2=-0.99 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7756.25 | risk_usd=137.5 | target_r=8.0 | r_result=-1.02 | mfe_r=0.04 | mae_r=1.02 | giveback_r=1.05 | day_open_to_entry_pts=7.25 | pre60_move_pts=26.25 | dist_from_day_high_pts=19.25 | dist_from_day_low_pts=11.25 | after60_move_pts=3.25 | target_hit_after_exit=False

## v7_stop5m__own

115 trades, net $3,241, win 48%, PF 1.66, avg R 0.29

### by exit
```
          n  win%    net$   avg$  avgR    PF
exit                                        
flatten  67    69  4241.0   63.3  0.60  7.94
stop     39     0 -4285.0 -109.9 -1.04  0.00
target    9   100  3285.0  365.0  3.72   inf
```

### by hour
```
       n  win%    net$  avg$  avgR    PF
hour                                    
09    33    48  1961.0  59.4  0.62  2.11
10    38    50   605.0  15.9  0.13  1.35
11     3    33  -110.0 -36.7 -0.41  0.52
13     6    33    42.0   7.1  0.20  1.10
14    29    48   815.0  28.1  0.28  2.29
15     6    50   -72.0 -12.0 -0.11  0.27
```

### by side
```
        n  win%    net$  avg$  avgR    PF
side                                     
long   57    51  2350.0  41.2  0.37  1.94
short  58    45   891.0  15.4  0.20  1.37
```

### by C_tercile
```
            n  win%    net$  avg$  avgR    PF
C_tercile                                    
low        39    44   858.0  22.0  0.23  1.53
mid        38    50   617.0  16.2  0.17  1.40
high       38    50  1766.0  46.5  0.46  2.02
```

### by with_day_move
```
                 n  win%    net$  avg$  avgR    PF
with_day_move                                     
False           12    33  -183.0 -15.2 -0.10  0.60
True           103    50  3424.0  33.2  0.33  1.77
```

### by wait_bin
```
           n  win%   net$  avg$  avgR    PF
wait_bin                                   
<=2m      35    51  771.0  22.0  0.26  1.59
2-5m      25    44  832.0  33.3  0.39  1.63
5-10m     25    44  625.0  25.0  0.18  1.53
10-20m    24    46  430.0  17.9  0.15  1.43
20-30m     6    67  583.0  97.2  0.96  7.76
```

### by weekday
```
            n  win%    net$  avg$  avgR    PF
weekday                                      
Friday     22    32   -50.0  -2.2  0.08  0.96
Monday     19    63  1794.0  94.4  0.83  4.97
Thursday   19    47   -10.0  -0.5  0.12  0.99
Tuesday    28    46   755.0  27.0  0.24  1.65
Wednesday  27    52   752.0  27.9  0.24  1.66
```

### lead-up medians, winners (55) vs losers (60)
```
                        winners  losers
day_open_to_entry_pts      8.75    7.75
pre60_move_pts            11.50   13.25
dist_from_day_high_pts    13.75   11.75
dist_from_day_low_pts     14.75   11.75
wait_mins                  4.50    5.00
C                          0.39    0.40
risk_usd                 102.50  105.00
target_r                   4.00    4.00
heat_before_1R_ticks      16.00   75.50
```

### best 5 trades
- date=2026-08-03 | entry_et=09:40 | side=long | level= | kind= | entry=7565.0 | stop=7552.75 | target=7614.0 | risk_ticks=49.0 | target_ticks=196.0 | exit=target | exit_et=12:16 | mins_in_trade=156.2 | qty=2 | pnl=474.5 | partial_qty=1 | partial_pnl=231.0 | mae_ticks=16.0 | mfe_ticks=197.0 | heat_before_1R_ticks=16.0 | clean_entry=False | max_fav_by_close_ticks=291.0 | close_vs_entry_ticks=256.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=191.0 | better_entry_30m_ticks=16.0 | best_exit_before_stop_ticks=291.0 | best_exit_et=15:02 | exit_capture_pct=66.0 | next_level=4H 08-03 02:00 high | next_level_ticks=4.0 | trade=2026-08-03 09:40 long | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:40 | wait_mins=0.3 | C=0.49 | swing=7566.25 | S=12.25 | str_h1=-0.2 | str_h2=0.46 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.39 | str_k1=1.0 | str_k2=-0.84 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7614.0 | risk_usd=122.5 | target_r=4.0 | r_result=3.87 | mfe_r=4.02 | mae_r=0.33 | giveback_r=0.12 | day_open_to_entry_pts=18.75 | pre60_move_pts=7.0 | dist_from_day_high_pts=6.0 | dist_from_day_low_pts=22.25 | after60_move_pts=4.5 | target_hit_after_exit=
- date=2026-05-05 | entry_et=09:43 | side=long | level= | kind= | entry=7268.0 | stop=7259.75 | target=7301.0 | risk_ticks=33.0 | target_ticks=132.0 | exit=flatten | exit_et=15:15 | mins_in_trade=331.2 | qty=3 | pnl=450.5 | partial_qty=2 | partial_pnl=309.5 | mae_ticks=5.0 | mfe_ticks=126.0 | heat_before_1R_ticks=4.0 | clean_entry=True | max_fav_by_close_ticks=127.0 | close_vs_entry_ticks=75.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=121.33 | better_entry_30m_ticks=4.0 | best_exit_before_stop_ticks=127.0 | best_exit_et=15:25 | exit_capture_pct=96.0 | next_level=4H 05-04 10:00 high | next_level_ticks=12.0 | trade=2026-05-05 09:43 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:43 | wait_mins=8.8 | C=0.47 | swing=7269.0 | S=8.25 | str_h1=0.2 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.31 | str_k1=1.0 | str_k2=-1.0 | str_k3=-0.44 | tp_level= | tp_index= | exit_price=7296.5 | risk_usd=123.75 | target_r=4.0 | r_result=3.64 | mfe_r=3.82 | mae_r=0.15 | giveback_r=0.14 | day_open_to_entry_pts=0.5 | pre60_move_pts=8.25 | dist_from_day_high_pts=6.0 | dist_from_day_low_pts=3.75 | after60_move_pts=3.25 | target_hit_after_exit=
- date=2026-09-21 | entry_et=10:05 | side=long | level= | kind= | entry=7770.25 | stop=7762.5 | target=7801.25 | risk_ticks=31.0 | target_ticks=124.0 | exit=target | exit_et=11:38 | mins_in_trade=92.8 | qty=3 | pnl=443.0 | partial_qty=2 | partial_pnl=289.5 | mae_ticks=10.0 | mfe_ticks=125.0 | heat_before_1R_ticks=10.0 | clean_entry=False | max_fav_by_close_ticks=308.0 | close_vs_entry_ticks=259.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=119.33 | better_entry_30m_ticks=10.0 | best_exit_before_stop_ticks=308.0 | best_exit_et=15:39 | exit_capture_pct=39.0 | next_level=4H 09-21 06:00 high | next_level_ticks=19.0 | trade=2026-09-21 10:05 long | trigger_et=09:55 | limit_placed_et=09:55 | fill_et=10:05 | wait_mins=10.4 | C=0.3 | swing=7771.25 | S=7.75 | str_h1=-0.2 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.65 | str_k1=0.0 | str_k2=-0.98 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7801.25 | risk_usd=116.25 | target_r=4.0 | r_result=3.81 | mfe_r=4.03 | mae_r=0.32 | giveback_r=0.18 | day_open_to_entry_pts=9.75 | pre60_move_pts=11.0 | dist_from_day_high_pts=5.75 | dist_from_day_low_pts=12.0 | after60_move_pts=23.5 | target_hit_after_exit=
- date=2026-06-29 | entry_et=09:37 | side=long | level= | kind= | entry=7461.75 | stop=7454.75 | target=7489.75 | risk_ticks=28.0 | target_ticks=112.0 | exit=target | exit_et=09:53 | mins_in_trade=16.2 | qty=3 | pnl=400.5 | partial_qty=2 | partial_pnl=262.0 | mae_ticks=6.0 | mfe_ticks=113.0 | heat_before_1R_ticks=6.0 | clean_entry=False | max_fav_by_close_ticks=161.0 | close_vs_entry_ticks=123.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=108.0 | better_entry_30m_ticks=80.0 | best_exit_before_stop_ticks=113.0 | best_exit_et=09:53 | exit_capture_pct=96.0 | next_level=4H 06-29 02:00 high | next_level_ticks=8.0 | trade=2026-06-29 09:37 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:37 | wait_mins=2.2 | C=0.48 | swing=7469.25 | S=7.0 | str_h1=-0.2 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.78 | str_k1=1.0 | str_k2=-0.97 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7489.75 | risk_usd=105.0 | target_r=4.0 | r_result=3.81 | mfe_r=4.04 | mae_r=0.21 | giveback_r=0.18 | day_open_to_entry_pts=4.5 | pre60_move_pts=11.5 | dist_from_day_high_pts=17.25 | dist_from_day_low_pts=17.25 | after60_move_pts=-3.75 | target_hit_after_exit=
- date=2026-08-11 | entry_et=10:00 | side=short | level= | kind= | entry=7785.5 | stop=7795.75 | target=7744.5 | risk_ticks=41.0 | target_ticks=164.0 | exit=target | exit_et=14:28 | mins_in_trade=268.1 | qty=2 | pnl=395.75 | partial_qty=1 | partial_pnl=192.25 | mae_ticks=6.0 | mfe_ticks=165.0 | heat_before_1R_ticks=6.0 | clean_entry=False | max_fav_by_close_ticks=190.0 | close_vs_entry_ticks=144.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=159.5 | better_entry_30m_ticks=6.0 | best_exit_before_stop_ticks=190.0 | best_exit_et=14:29 | exit_capture_pct=84.0 | next_level=4H 08-11 02:00 high | next_level_ticks=4.0 | trade=2026-08-11 10:00 short | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=10:00 | wait_mins=25.9 | C=0.3 | swing=7785.25 | S=10.25 | str_h1=-0.2 | str_h2=-0.82 | str_h3=0.02 | str_l1=0.5 | str_l2=1.0 | str_l3=0.36 | str_k1=1.0 | str_k2=-0.03 | str_k3=-0.39 | tp_level= | tp_index= | exit_price=7744.5 | risk_usd=102.5 | target_r=4.0 | r_result=3.86 | mfe_r=4.02 | mae_r=0.15 | giveback_r=0.13 | day_open_to_entry_pts=6.25 | pre60_move_pts=8.5 | dist_from_day_high_pts=7.0 | dist_from_day_low_pts=13.75 | after60_move_pts=6.5 | target_hit_after_exit=

### worst 5 trades
- date=2025-12-11 | entry_et=10:09 | side=short | level= | kind= | entry=6863.5 | stop=6877.5 | target=6817.5 | risk_ticks=56.0 | target_ticks=184.0 | exit=stop | exit_et=10:22 | mins_in_trade=12.4 | qty=2 | pnl=-145.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=56.0 | mfe_ticks=22.0 | heat_before_1R_ticks=183.0 | clean_entry=False | max_fav_by_close_ticks=25.0 | close_vs_entry_ticks=-158.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-57.0 | better_entry_30m_ticks=85.0 | best_exit_before_stop_ticks=22.0 | best_exit_et=10:11 | exit_capture_pct=-259.0 | next_level=4H 12-10 10:00 high | next_level_ticks=14.0 | trade=2025-12-11 10:09 short | trigger_et=09:50 | limit_placed_et=09:50 | fill_et=10:09 | wait_mins=19.7 | C=0.43 | swing=6862.5 | S=14.0 | str_h1=0.0 | str_h2=0.62 | str_h3=0.02 | str_l1=0.5 | str_l2=1.0 | str_l3=0.36 | str_k1=1.0 | str_k2=-0.04 | str_k3=-0.47 | tp_level=6817.5 | tp_index=0.0 | exit_price=6877.75 | risk_usd=140.0 | target_r=3.29 | r_result=-1.04 | mfe_r=0.39 | mae_r=1.0 | giveback_r=1.41 | day_open_to_entry_pts=4.5 | pre60_move_pts=13.75 | dist_from_day_high_pts=11.75 | dist_from_day_low_pts=25.5 | after60_move_pts=20.5 | target_hit_after_exit=False
- date=2026-06-10 | entry_et=13:41 | side=short | level= | kind= | entry=7305.25 | stop=7319.25 | target=7247.25 | risk_ticks=56.0 | target_ticks=232.0 | exit=stop | exit_et=13:46 | mins_in_trade=5.8 | qty=2 | pnl=-145.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=56.0 | mfe_ticks=25.0 | heat_before_1R_ticks=133.0 | clean_entry=False | max_fav_by_close_ticks=119.0 | close_vs_entry_ticks=61.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-57.0 | better_entry_30m_ticks=133.0 | best_exit_before_stop_ticks=25.0 | best_exit_et=13:44 | exit_capture_pct=-228.0 | next_level=4H 06-09 10:00 low | next_level_ticks=232.0 | trade=2026-06-10 13:41 short | trigger_et=13:40 | limit_placed_et=13:40 | fill_et=13:41 | wait_mins=1.1 | C=0.56 | swing=7305.0 | S=14.0 | str_h1=0.0 | str_h2=0.3 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.28 | str_k1=1.0 | str_k2=-0.98 | str_k3=1.0 | tp_level=7247.25 | tp_index=0.0 | exit_price=7319.5 | risk_usd=140.0 | target_r=4.14 | r_result=-1.04 | mfe_r=0.45 | mae_r=1.0 | giveback_r=1.46 | day_open_to_entry_pts=49.75 | pre60_move_pts=37.25 | dist_from_day_high_pts=99.5 | dist_from_day_low_pts=4.75 | after60_move_pts=18.0 | target_hit_after_exit=False
- date=2026-07-31 | entry_et=09:37 | side=long | level= | kind= | entry=7506.5 | stop=7479.0 | target=7616.5 | risk_ticks=110.0 | target_ticks=440.0 | exit=stop | exit_et=09:45 | mins_in_trade=7.9 | qty=1 | pnl=-140.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=112.0 | mfe_ticks=11.0 | heat_before_1R_ticks=316.0 | clean_entry=False | max_fav_by_close_ticks=138.0 | close_vs_entry_ticks=125.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-111.0 | better_entry_30m_ticks=260.0 | best_exit_before_stop_ticks=11.0 | best_exit_et=09:38 | exit_capture_pct=-1009.0 | next_level=4H 07-30 22:00 high | next_level_ticks=17.0 | trade=2026-07-31 09:37 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:37 | wait_mins=2.8 | C=0.37 | swing=7511.5 | S=27.5 | str_h1=0.0 | str_h2=0.66 | str_h3=0.38 | str_l1=0.5 | str_l2=1.0 | str_l3=-0.17 | str_k1=1.0 | str_k2=-0.77 | str_k3=-0.41 | tp_level= | tp_index= | exit_price=7478.75 | risk_usd=137.5 | target_r=4.0 | r_result=-1.02 | mfe_r=0.1 | mae_r=1.02 | giveback_r=1.11 | day_open_to_entry_pts=7.5 | pre60_move_pts=26.25 | dist_from_day_high_pts=9.0 | dist_from_day_low_pts=8.75 | after60_move_pts=3.75 | target_hit_after_exit=False
- date=2026-03-13 | entry_et=09:50 | side=long | level= | kind= | entry=6724.5 | stop=6697.25 | target=6833.5 | risk_ticks=109.0 | target_ticks=436.0 | exit=stop | exit_et=10:17 | mins_in_trade=27.3 | qty=1 | pnl=-139.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=109.0 | mfe_ticks=33.0 | heat_before_1R_ticks=390.0 | clean_entry=False | max_fav_by_close_ticks=33.0 | close_vs_entry_ticks=-362.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-110.0 | better_entry_30m_ticks=133.0 | best_exit_before_stop_ticks=33.0 | best_exit_et=09:54 | exit_capture_pct=-333.0 | next_level=4H 03-12 10:00 high | next_level_ticks=19.0 | trade=2026-03-13 09:50 long | trigger_et=09:45 | limit_placed_et=09:45 | fill_et=09:50 | wait_mins=5.0 | C=0.44 | swing=6725.25 | S=27.25 | str_h1=-0.6 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.39 | str_k1=1.0 | str_k2=-0.99 | str_k3=-0.15 | tp_level= | tp_index= | exit_price=6697.0 | risk_usd=136.25 | target_r=4.0 | r_result=-1.02 | mfe_r=0.3 | mae_r=1.0 | giveback_r=1.31 | day_open_to_entry_pts=18.0 | pre60_move_pts=10.75 | dist_from_day_high_pts=13.0 | dist_from_day_low_pts=21.25 | after60_move_pts=19.5 | target_hit_after_exit=False
- date=2026-04-16 | entry_et=10:06 | side=short | level= | kind= | entry=7058.0 | stop=7071.25 | target=7017.25 | risk_ticks=53.0 | target_ticks=163.0 | exit=stop | exit_et=11:09 | mins_in_trade=62.6 | qty=2 | pnl=-138.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=53.0 | mfe_ticks=41.0 | heat_before_1R_ticks=124.0 | clean_entry=False | max_fav_by_close_ticks=41.0 | close_vs_entry_ticks=-80.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-54.0 | better_entry_30m_ticks=18.0 | best_exit_before_stop_ticks=41.0 | best_exit_et=10:23 | exit_capture_pct=-132.0 | next_level=4H 04-15 18:00 low | next_level_ticks=10.0 | trade=2026-04-16 10:06 short | trigger_et=09:55 | limit_placed_et=09:55 | fill_et=10:06 | wait_mins=11.7 | C=0.44 | swing=7059.0 | S=13.25 | str_h1=-0.6 | str_h2=-0.38 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.58 | str_k1=1.0 | str_k2=-0.98 | str_k3=-0.36 | tp_level=7017.25 | tp_index=0.0 | exit_price=7071.5 | risk_usd=132.5 | target_r=3.08 | r_result=-1.04 | mfe_r=0.77 | mae_r=1.0 | giveback_r=1.79 | day_open_to_entry_pts=13.5 | pre60_move_pts=21.0 | dist_from_day_high_pts=16.0 | dist_from_day_low_pts=11.5 | after60_move_pts=4.0 | target_hit_after_exit=False

## v7_tp6__own

95 trades, net $3,893, win 53%, PF 1.95, avg R 0.42

### by exit
```
          n  win%    net$   avg$  avgR     PF
exit                                         
flatten  59    78  5430.0   92.0  0.84  14.98
stop     32     0 -3693.0 -115.4 -1.05   0.00
target    4   100  2156.0  539.0  5.92    inf
```

### by hour
```
       n  win%    net$  avg$  avgR    PF
hour                                    
09    33    45  2236.0  67.8  0.73  2.19
10    38    58   972.0  25.6  0.24  1.55
11     2     0  -157.0 -78.4 -0.90  0.00
13     4    50   279.0  69.8  0.70  2.97
14    17    59   552.0  32.4  0.33  5.22
15     1   100    11.0  11.0  0.10   inf
```

### by side
```
        n  win%    net$  avg$  avgR    PF
side                                     
long   52    56  2094.0  40.3  0.37  1.97
short  43    49  1799.0  41.8  0.47  1.94
```

### by C_tercile
```
            n  win%    net$  avg$  avgR    PF
C_tercile                                    
low        32    47  1421.0  44.4  0.42  2.00
mid        31    58   733.0  23.6  0.28  1.57
high       32    53  1739.0  54.3  0.55  2.26
```

### by with_day_move
```
                n  win%    net$  avg$  avgR    PF
with_day_move                                    
False           8    25   -11.0  -1.4 -0.05  0.95
True           87    55  3904.0  44.9  0.46  2.01
```

### by wait_bin
```
           n  win%    net$   avg$  avgR     PF
wait_bin                                      
<=2m      31    61  1457.0   47.0  0.48   2.49
2-5m      21    43   674.0   32.1  0.44   1.61
5-10m     20    50   494.0   24.7  0.24   1.45
10-20m    18    44   585.0   32.5  0.26   1.66
20-30m     5    80   682.0  136.4  1.25  67.56
```

### by weekday
```
            n  win%    net$   avg$  avgR    PF
weekday                                       
Friday     19    53   984.0   51.8  0.63  2.08
Monday     15    60  1558.0  103.8  0.82  4.19
Thursday   16    50   153.0    9.6  0.27  1.16
Tuesday    24    50   714.0   29.8  0.26  1.71
Wednesday  21    52   484.0   23.1  0.22  1.65
```

### lead-up medians, winners (50) vs losers (45)
```
                        winners  losers
day_open_to_entry_pts      8.62     6.5
pre60_move_pts            12.50    12.5
dist_from_day_high_pts    10.62     9.0
dist_from_day_low_pts     15.00    10.5
wait_mins                  4.05     5.0
C                          0.39     0.4
risk_usd                 113.75   105.0
target_r                   6.00     6.0
heat_before_1R_ticks      23.50    75.0
```

### best 5 trades
- date=2026-08-03 | entry_et=09:40 | side=long | level= | kind= | entry=7565.0 | stop=7552.75 | target=7638.5 | risk_ticks=49.0 | target_ticks=294.0 | exit=flatten | exit_et=15:15 | mins_in_trade=334.7 | qty=2 | pnl=687.0 | partial_qty=1 | partial_pnl=347.25 | mae_ticks=16.0 | mfe_ticks=291.0 | heat_before_1R_ticks=16.0 | clean_entry=False | max_fav_by_close_ticks=291.0 | close_vs_entry_ticks=256.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=276.0 | better_entry_30m_ticks=16.0 | best_exit_before_stop_ticks=291.0 | best_exit_et=15:02 | exit_capture_pct=95.0 | next_level=4H 08-03 02:00 high | next_level_ticks=4.0 | trade=2026-08-03 09:40 long | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:40 | wait_mins=0.3 | C=0.49 | swing=7566.25 | S=12.25 | str_h1=-0.2 | str_h2=0.46 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.39 | str_k1=1.0 | str_k2=-0.84 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7633.25 | risk_usd=122.5 | target_r=6.0 | r_result=5.61 | mfe_r=5.94 | mae_r=0.33 | giveback_r=0.31 | day_open_to_entry_pts=18.75 | pre60_move_pts=7.0 | dist_from_day_high_pts=6.0 | dist_from_day_low_pts=22.25 | after60_move_pts=4.0 | target_hit_after_exit=
- date=2026-09-21 | entry_et=10:05 | side=long | level= | kind= | entry=7770.25 | stop=7762.5 | target=7816.75 | risk_ticks=31.0 | target_ticks=186.0 | exit=target | exit_et=12:27 | mins_in_trade=141.8 | qty=3 | pnl=668.0 | partial_qty=2 | partial_pnl=437.0 | mae_ticks=10.0 | mfe_ticks=187.0 | heat_before_1R_ticks=10.0 | clean_entry=False | max_fav_by_close_ticks=308.0 | close_vs_entry_ticks=259.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=179.33 | better_entry_30m_ticks=10.0 | best_exit_before_stop_ticks=308.0 | best_exit_et=15:39 | exit_capture_pct=58.0 | next_level=4H 09-21 06:00 high | next_level_ticks=19.0 | trade=2026-09-21 10:05 long | trigger_et=09:55 | limit_placed_et=09:55 | fill_et=10:05 | wait_mins=10.4 | C=0.3 | swing=7771.25 | S=7.75 | str_h1=-0.2 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.65 | str_k1=0.0 | str_k2=-0.98 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7816.75 | risk_usd=116.25 | target_r=6.0 | r_result=5.75 | mfe_r=6.03 | mae_r=0.32 | giveback_r=0.25 | day_open_to_entry_pts=9.75 | pre60_move_pts=11.0 | dist_from_day_high_pts=5.75 | dist_from_day_low_pts=12.0 | after60_move_pts=11.25 | target_hit_after_exit=
- date=2026-10-16 | entry_et=09:44 | side=short | level= | kind= | entry=7789.5 | stop=7807.75 | target=7680.0 | risk_ticks=73.0 | target_ticks=438.0 | exit=target | exit_et=14:55 | mins_in_trade=311.2 | qty=1 | pnl=546.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=28.0 | mfe_ticks=439.0 | heat_before_1R_ticks=28.0 | clean_entry=False | max_fav_by_close_ticks=454.0 | close_vs_entry_ticks=355.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=438.0 | better_entry_30m_ticks=18.0 | best_exit_before_stop_ticks=454.0 | best_exit_et=15:07 | exit_capture_pct=96.0 | next_level=4H 10-15 22:00 low | next_level_ticks=9.0 | trade=2026-10-16 09:44 short | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:44 | wait_mins=4.7 | C=0.32 | swing=7792.5 | S=18.25 | str_h1=-0.6 | str_h2=-0.28 | str_h3=0.15 | str_l1=0.5 | str_l2=1.0 | str_l3=0.34 | str_k1=1.0 | str_k2=-0.29 | str_k3=-0.2 | tp_level= | tp_index= | exit_price=7680.0 | risk_usd=91.25 | target_r=6.0 | r_result=5.98 | mfe_r=6.01 | mae_r=0.38 | giveback_r=0.01 | day_open_to_entry_pts=13.25 | pre60_move_pts=14.5 | dist_from_day_high_pts=13.75 | dist_from_day_low_pts=9.0 | after60_move_pts=4.0 | target_hit_after_exit=
- date=2026-10-30 | entry_et=09:39 | side=short | level= | kind= | entry=7662.25 | stop=7678.25 | target=7566.25 | risk_ticks=64.0 | target_ticks=384.0 | exit=target | exit_et=14:30 | mins_in_trade=291.2 | qty=1 | pnl=478.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=30.0 | mfe_ticks=385.0 | heat_before_1R_ticks=30.0 | clean_entry=False | max_fav_by_close_ticks=416.0 | close_vs_entry_ticks=190.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=384.0 | better_entry_30m_ticks=30.0 | best_exit_before_stop_ticks=416.0 | best_exit_et=14:52 | exit_capture_pct=92.0 | next_level= | next_level_ticks= | trade=2026-10-30 09:39 short | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:39 | wait_mins=4.1 | C=0.56 | swing=7664.0 | S=16.0 | str_h1=0.6 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.87 | str_k1=1.0 | str_k2=-0.97 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7566.25 | risk_usd=80.0 | target_r=6.0 | r_result=5.98 | mfe_r=6.02 | mae_r=0.47 | giveback_r=0.02 | day_open_to_entry_pts=7.25 | pre60_move_pts=18.0 | dist_from_day_high_pts=7.75 | dist_from_day_low_pts=12.5 | after60_move_pts=8.0 | target_hit_after_exit=
- date=2026-02-12 | entry_et=09:51 | side=short | level= | kind= | entry=6976.5 | stop=6992.0 | target=6883.5 | risk_ticks=62.0 | target_ticks=372.0 | exit=target | exit_et=11:22 | mins_in_trade=91.1 | qty=1 | pnl=463.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=10.0 | mfe_ticks=373.0 | heat_before_1R_ticks=10.0 | clean_entry=False | max_fav_by_close_ticks=538.0 | close_vs_entry_ticks=484.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=372.0 | better_entry_30m_ticks=10.0 | best_exit_before_stop_ticks=538.0 | best_exit_et=15:51 | exit_capture_pct=69.0 | next_level=4H 02-12 02:00 low | next_level_ticks=7.0 | trade=2026-02-12 09:51 short | trigger_et=09:50 | limit_placed_et=09:50 | fill_et=09:51 | wait_mins=1.4 | C=0.38 | swing=6973.5 | S=15.5 | str_h1=0.6 | str_h2=-0.57 | str_h3=-0.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.36 | str_k1=1.0 | str_k2=-0.02 | str_k3=-0.46 | tp_level= | tp_index= | exit_price=6883.5 | risk_usd=77.5 | target_r=6.0 | r_result=5.98 | mfe_r=6.02 | mae_r=0.16 | giveback_r=0.02 | day_open_to_entry_pts=5.0 | pre60_move_pts=12.5 | dist_from_day_high_pts=16.25 | dist_from_day_low_pts=7.0 | after60_move_pts=11.75 | target_hit_after_exit=

### worst 5 trades
- date=2025-12-11 | entry_et=10:09 | side=short | level= | kind= | entry=6863.5 | stop=6877.5 | target=6779.5 | risk_ticks=56.0 | target_ticks=336.0 | exit=stop | exit_et=10:22 | mins_in_trade=12.4 | qty=2 | pnl=-145.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=56.0 | mfe_ticks=22.0 | heat_before_1R_ticks=183.0 | clean_entry=False | max_fav_by_close_ticks=25.0 | close_vs_entry_ticks=-158.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-57.0 | better_entry_30m_ticks=85.0 | best_exit_before_stop_ticks=22.0 | best_exit_et=10:11 | exit_capture_pct=-259.0 | next_level=4H 12-10 10:00 high | next_level_ticks=14.0 | trade=2025-12-11 10:09 short | trigger_et=09:50 | limit_placed_et=09:50 | fill_et=10:09 | wait_mins=19.7 | C=0.43 | swing=6862.5 | S=14.0 | str_h1=0.0 | str_h2=0.62 | str_h3=0.02 | str_l1=0.5 | str_l2=1.0 | str_l3=0.36 | str_k1=1.0 | str_k2=-0.04 | str_k3=-0.47 | tp_level= | tp_index= | exit_price=6877.75 | risk_usd=140.0 | target_r=6.0 | r_result=-1.04 | mfe_r=0.39 | mae_r=1.0 | giveback_r=1.41 | day_open_to_entry_pts=4.5 | pre60_move_pts=13.75 | dist_from_day_high_pts=11.75 | dist_from_day_low_pts=25.5 | after60_move_pts=20.5 | target_hit_after_exit=False
- date=2025-12-11 | entry_et=10:35 | side=long | level= | kind= | entry=6876.0 | stop=6862.0 | target=6960.0 | risk_ticks=56.0 | target_ticks=336.0 | exit=stop | exit_et=10:50 | mins_in_trade=15.8 | qty=2 | pnl=-145.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=56.0 | mfe_ticks=14.0 | heat_before_1R_ticks=75.0 | clean_entry=False | max_fav_by_close_ticks=133.0 | close_vs_entry_ticks=108.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-57.0 | better_entry_30m_ticks=75.0 | best_exit_before_stop_ticks=14.0 | best_exit_et=10:39 | exit_capture_pct=-407.0 | next_level=4H 12-11 06:00 high | next_level_ticks=4.0 | trade=2025-12-11 10:35 long | trigger_et=10:25 | limit_placed_et=10:25 | fill_et=10:35 | wait_mins=10.0 | C=0.34 | swing=6875.25 | S=14.0 | str_h1=0.0 | str_h2=-0.62 | str_h3=0.37 | str_l1=0.5 | str_l2=1.0 | str_l3=0.34 | str_k1=1.0 | str_k2=-0.74 | str_k3=-0.25 | tp_level= | tp_index= | exit_price=6861.75 | risk_usd=140.0 | target_r=6.0 | r_result=-1.04 | mfe_r=0.25 | mae_r=1.0 | giveback_r=1.27 | day_open_to_entry_pts=8.0 | pre60_move_pts=11.0 | dist_from_day_high_pts=8.75 | dist_from_day_low_pts=38.0 | after60_move_pts=24.75 | target_hit_after_exit=False
- date=2026-02-10 | entry_et=10:00 | side=long | level= | kind= | entry=6997.5 | stop=6970.0 | target=7162.5 | risk_ticks=110.0 | target_ticks=660.0 | exit=stop | exit_et=13:52 | mins_in_trade=232.0 | qty=1 | pnl=-140.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=110.0 | mfe_ticks=36.0 | heat_before_1R_ticks=140.0 | clean_entry=False | max_fav_by_close_ticks=36.0 | close_vs_entry_ticks=-134.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-111.0 | better_entry_30m_ticks=41.0 | best_exit_before_stop_ticks=36.0 | best_exit_et=10:31 | exit_capture_pct=-308.0 | next_level=4H 02-09 14:00 high | next_level_ticks=12.0 | trade=2026-02-10 10:00 long | trigger_et=10:00 | limit_placed_et=10:00 | fill_et=10:00 | wait_mins=0.0 | C=0.51 | swing=6996.5 | S=27.5 | str_h1=-0.2 | str_h2=0.25 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.41 | str_k1=1.0 | str_k2=-0.75 | str_k3=-0.46 | tp_level= | tp_index= | exit_price=6969.75 | risk_usd=137.5 | target_r=6.0 | r_result=-1.02 | mfe_r=0.33 | mae_r=1.0 | giveback_r=1.34 | day_open_to_entry_pts=7.75 | pre60_move_pts=13.0 | dist_from_day_high_pts=4.75 | dist_from_day_low_pts=22.5 | after60_move_pts=12.5 | target_hit_after_exit=False
- date=2026-07-31 | entry_et=09:37 | side=long | level= | kind= | entry=7506.5 | stop=7479.0 | target=7671.5 | risk_ticks=110.0 | target_ticks=660.0 | exit=stop | exit_et=09:45 | mins_in_trade=7.9 | qty=1 | pnl=-140.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=112.0 | mfe_ticks=11.0 | heat_before_1R_ticks=316.0 | clean_entry=False | max_fav_by_close_ticks=138.0 | close_vs_entry_ticks=125.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-111.0 | better_entry_30m_ticks=260.0 | best_exit_before_stop_ticks=11.0 | best_exit_et=09:38 | exit_capture_pct=-1009.0 | next_level=4H 07-30 22:00 high | next_level_ticks=17.0 | trade=2026-07-31 09:37 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:37 | wait_mins=2.8 | C=0.37 | swing=7511.5 | S=27.5 | str_h1=0.0 | str_h2=0.66 | str_h3=0.38 | str_l1=0.5 | str_l2=1.0 | str_l3=-0.17 | str_k1=1.0 | str_k2=-0.77 | str_k3=-0.41 | tp_level= | tp_index= | exit_price=7478.75 | risk_usd=137.5 | target_r=6.0 | r_result=-1.02 | mfe_r=0.1 | mae_r=1.02 | giveback_r=1.11 | day_open_to_entry_pts=7.5 | pre60_move_pts=26.25 | dist_from_day_high_pts=9.0 | dist_from_day_low_pts=8.75 | after60_move_pts=3.75 | target_hit_after_exit=False
- date=2026-10-15 | entry_et=10:00 | side=short | level= | kind= | entry=7728.5 | stop=7756.0 | target=7563.5 | risk_ticks=110.0 | target_ticks=660.0 | exit=stop | exit_et=10:38 | mins_in_trade=38.8 | qty=1 | pnl=-140.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=112.0 | mfe_ticks=4.0 | heat_before_1R_ticks=293.0 | clean_entry=False | max_fav_by_close_ticks=4.0 | close_vs_entry_ticks=-259.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-111.0 | better_entry_30m_ticks=99.0 | best_exit_before_stop_ticks=4.0 | best_exit_et=10:00 | exit_capture_pct=-2775.0 | next_level=4H 10-15 06:00 low | next_level_ticks=45.0 | trade=2026-10-15 10:00 short | trigger_et=09:55 | limit_placed_et=09:55 | fill_et=10:00 | wait_mins=5.1 | C=0.52 | swing=7728.75 | S=27.5 | str_h1=0.2 | str_h2=0.74 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.31 | str_k1=1.0 | str_k2=-0.99 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7756.25 | risk_usd=137.5 | target_r=6.0 | r_result=-1.02 | mfe_r=0.04 | mae_r=1.02 | giveback_r=1.05 | day_open_to_entry_pts=7.25 | pre60_move_pts=26.25 | dist_from_day_high_pts=19.25 | dist_from_day_low_pts=11.25 | after60_move_pts=3.25 | target_hit_after_exit=False

## v7_tp8__own

95 trades, net $3,885, win 53%, PF 1.95, avg R 0.41

### by exit
```
          n  win%    net$   avg$  avgR     PF
exit                                         
flatten  62    79  6685.0  107.8  1.05  18.21
stop     32     0 -3693.0 -115.4 -1.05   0.00
target    1   100   893.0  893.0  7.68    inf
```

### by hour
```
       n  win%    net$  avg$  avgR    PF
hour                                    
09    33    45  2003.0  60.7  0.65  2.06
10    38    58  1197.0  31.5  0.29  1.68
11     2     0  -157.0 -78.4 -0.90  0.00
13     4    50   279.0  69.8  0.70  2.97
14    17    59   552.0  32.4  0.33  5.22
15     1   100    11.0  11.0  0.10   inf
```

### by side
```
        n  win%    net$  avg$  avgR    PF
side                                     
long   52    56  2311.0  44.4  0.41  2.07
short  43    49  1574.0  36.6  0.41  1.82
```

### by C_tercile
```
            n  win%    net$  avg$  avgR    PF
C_tercile                                    
low        32    47  1544.0  48.2  0.45  2.09
mid        31    58   716.0  23.1  0.28  1.56
high       32    53  1625.0  50.8  0.50  2.18
```

### by with_day_move
```
                n  win%    net$  avg$  avgR    PF
with_day_move                                    
False           8    25   -11.0  -1.4 -0.05  0.95
True           87    55  3896.0  44.8  0.45  2.00
```

### by wait_bin
```
           n  win%    net$   avg$  avgR     PF
wait_bin                                      
<=2m      31    61  1434.0   46.2  0.47   2.47
2-5m      21    43   465.0   22.1  0.32   1.42
5-10m     20    50   494.0   24.7  0.24   1.45
10-20m    18    44   810.0   45.0  0.37   1.91
20-30m     5    80   682.0  136.4  1.25  67.56
```

### by weekday
```
            n  win%    net$   avg$  avgR    PF
weekday                                       
Friday     19    53   775.0   40.8  0.51  1.85
Monday     15    60  1775.0  118.3  0.95  4.63
Thursday   16    50   137.0    8.6  0.26  1.15
Tuesday    24    50   714.0   29.8  0.26  1.71
Wednesday  21    52   484.0   23.1  0.22  1.65
```

### lead-up medians, winners (50) vs losers (45)
```
                        winners  losers
day_open_to_entry_pts      8.62     6.5
pre60_move_pts            12.50    12.5
dist_from_day_high_pts    10.62     9.0
dist_from_day_low_pts     15.00    10.5
wait_mins                  4.05     5.0
C                          0.39     0.4
risk_usd                 113.75   105.0
target_r                   8.00     8.0
heat_before_1R_ticks      23.50    75.0
```

### best 5 trades
- date=2026-09-21 | entry_et=10:05 | side=long | level= | kind= | entry=7770.25 | stop=7762.5 | target=7832.25 | risk_ticks=31.0 | target_ticks=248.0 | exit=target | exit_et=14:14 | mins_in_trade=249.2 | qty=3 | pnl=893.0 | partial_qty=2 | partial_pnl=584.5 | mae_ticks=10.0 | mfe_ticks=249.0 | heat_before_1R_ticks=10.0 | clean_entry=False | max_fav_by_close_ticks=308.0 | close_vs_entry_ticks=259.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=239.33 | better_entry_30m_ticks=10.0 | best_exit_before_stop_ticks=308.0 | best_exit_et=15:39 | exit_capture_pct=78.0 | next_level=4H 09-21 06:00 high | next_level_ticks=19.0 | trade=2026-09-21 10:05 long | trigger_et=09:55 | limit_placed_et=09:55 | fill_et=10:05 | wait_mins=10.4 | C=0.3 | swing=7771.25 | S=7.75 | str_h1=-0.2 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.65 | str_k1=0.0 | str_k2=-0.98 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7832.25 | risk_usd=116.25 | target_r=8.0 | r_result=7.68 | mfe_r=8.03 | mae_r=0.32 | giveback_r=0.31 | day_open_to_entry_pts=9.75 | pre60_move_pts=11.0 | dist_from_day_high_pts=5.75 | dist_from_day_low_pts=12.0 | after60_move_pts=12.5 | target_hit_after_exit=
- date=2026-08-03 | entry_et=09:40 | side=long | level= | kind= | entry=7565.0 | stop=7552.75 | target=7663.0 | risk_ticks=49.0 | target_ticks=392.0 | exit=flatten | exit_et=15:15 | mins_in_trade=334.7 | qty=2 | pnl=679.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=16.0 | mfe_ticks=291.0 | heat_before_1R_ticks=16.0 | clean_entry=False | max_fav_by_close_ticks=291.0 | close_vs_entry_ticks=256.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=273.0 | better_entry_30m_ticks=16.0 | best_exit_before_stop_ticks=291.0 | best_exit_et=15:02 | exit_capture_pct=94.0 | next_level=4H 08-03 02:00 high | next_level_ticks=4.0 | trade=2026-08-03 09:40 long | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:40 | wait_mins=0.3 | C=0.49 | swing=7566.25 | S=12.25 | str_h1=-0.2 | str_h2=0.46 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.39 | str_k1=1.0 | str_k2=-0.84 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7633.25 | risk_usd=122.5 | target_r=8.0 | r_result=5.55 | mfe_r=5.94 | mae_r=0.33 | giveback_r=0.37 | day_open_to_entry_pts=18.75 | pre60_move_pts=7.0 | dist_from_day_high_pts=6.0 | dist_from_day_low_pts=22.25 | after60_move_pts=4.0 | target_hit_after_exit=
- date=2026-02-12 | entry_et=09:51 | side=short | level= | kind= | entry=6976.5 | stop=6992.0 | target=6852.5 | risk_ticks=62.0 | target_ticks=496.0 | exit=flatten | exit_et=15:15 | mins_in_trade=323.6 | qty=1 | pnl=447.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=10.0 | mfe_ticks=466.0 | heat_before_1R_ticks=10.0 | clean_entry=False | max_fav_by_close_ticks=538.0 | close_vs_entry_ticks=484.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=359.0 | better_entry_30m_ticks=10.0 | best_exit_before_stop_ticks=538.0 | best_exit_et=15:51 | exit_capture_pct=67.0 | next_level=4H 02-12 02:00 low | next_level_ticks=7.0 | trade=2026-02-12 09:51 short | trigger_et=09:50 | limit_placed_et=09:50 | fill_et=09:51 | wait_mins=1.4 | C=0.38 | swing=6973.5 | S=15.5 | str_h1=0.6 | str_h2=-0.57 | str_h3=-0.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.36 | str_k1=1.0 | str_k2=-0.02 | str_k3=-0.46 | tp_level= | tp_index= | exit_price=6886.75 | risk_usd=77.5 | target_r=8.0 | r_result=5.77 | mfe_r=7.52 | mae_r=0.16 | giveback_r=1.73 | day_open_to_entry_pts=5.0 | pre60_move_pts=12.5 | dist_from_day_high_pts=16.25 | dist_from_day_low_pts=7.0 | after60_move_pts=44.75 | target_hit_after_exit=
- date=2026-10-16 | entry_et=09:44 | side=short | level= | kind= | entry=7789.5 | stop=7807.75 | target=7643.5 | risk_ticks=73.0 | target_ticks=584.0 | exit=flatten | exit_et=15:15 | mins_in_trade=330.3 | qty=1 | pnl=443.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=28.0 | mfe_ticks=454.0 | heat_before_1R_ticks=28.0 | clean_entry=False | max_fav_by_close_ticks=454.0 | close_vs_entry_ticks=355.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=356.0 | better_entry_30m_ticks=18.0 | best_exit_before_stop_ticks=454.0 | best_exit_et=15:07 | exit_capture_pct=78.0 | next_level=4H 10-15 22:00 low | next_level_ticks=9.0 | trade=2026-10-16 09:44 short | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:44 | wait_mins=4.7 | C=0.32 | swing=7792.5 | S=18.25 | str_h1=-0.6 | str_h2=-0.28 | str_h3=0.15 | str_l1=0.5 | str_l2=1.0 | str_l3=0.34 | str_k1=1.0 | str_k2=-0.29 | str_k3=-0.2 | tp_level= | tp_index= | exit_price=7700.5 | risk_usd=91.25 | target_r=8.0 | r_result=4.86 | mfe_r=6.22 | mae_r=0.38 | giveback_r=1.34 | day_open_to_entry_pts=13.25 | pre60_move_pts=14.5 | dist_from_day_high_pts=13.75 | dist_from_day_low_pts=9.0 | after60_move_pts=12.25 | target_hit_after_exit=
- date=2026-05-05 | entry_et=09:43 | side=long | level= | kind= | entry=7268.0 | stop=7259.75 | target=7334.0 | risk_ticks=33.0 | target_ticks=264.0 | exit=flatten | exit_et=15:15 | mins_in_trade=331.2 | qty=3 | pnl=423.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=5.0 | mfe_ticks=126.0 | heat_before_1R_ticks=4.0 | clean_entry=True | max_fav_by_close_ticks=127.0 | close_vs_entry_ticks=75.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=114.0 | better_entry_30m_ticks=4.0 | best_exit_before_stop_ticks=127.0 | best_exit_et=15:25 | exit_capture_pct=90.0 | next_level=4H 05-04 10:00 high | next_level_ticks=12.0 | trade=2026-05-05 09:43 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:43 | wait_mins=8.8 | C=0.47 | swing=7269.0 | S=8.25 | str_h1=0.2 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.31 | str_k1=1.0 | str_k2=-1.0 | str_k3=-0.44 | tp_level= | tp_index= | exit_price=7296.5 | risk_usd=123.75 | target_r=8.0 | r_result=3.42 | mfe_r=3.82 | mae_r=0.15 | giveback_r=0.36 | day_open_to_entry_pts=0.5 | pre60_move_pts=8.25 | dist_from_day_high_pts=6.0 | dist_from_day_low_pts=3.75 | after60_move_pts=3.25 | target_hit_after_exit=

### worst 5 trades
- date=2025-12-11 | entry_et=10:09 | side=short | level= | kind= | entry=6863.5 | stop=6877.5 | target=6751.5 | risk_ticks=56.0 | target_ticks=448.0 | exit=stop | exit_et=10:22 | mins_in_trade=12.4 | qty=2 | pnl=-145.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=56.0 | mfe_ticks=22.0 | heat_before_1R_ticks=183.0 | clean_entry=False | max_fav_by_close_ticks=25.0 | close_vs_entry_ticks=-158.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-57.0 | better_entry_30m_ticks=85.0 | best_exit_before_stop_ticks=22.0 | best_exit_et=10:11 | exit_capture_pct=-259.0 | next_level=4H 12-10 10:00 high | next_level_ticks=14.0 | trade=2025-12-11 10:09 short | trigger_et=09:50 | limit_placed_et=09:50 | fill_et=10:09 | wait_mins=19.7 | C=0.43 | swing=6862.5 | S=14.0 | str_h1=0.0 | str_h2=0.62 | str_h3=0.02 | str_l1=0.5 | str_l2=1.0 | str_l3=0.36 | str_k1=1.0 | str_k2=-0.04 | str_k3=-0.47 | tp_level= | tp_index= | exit_price=6877.75 | risk_usd=140.0 | target_r=8.0 | r_result=-1.04 | mfe_r=0.39 | mae_r=1.0 | giveback_r=1.41 | day_open_to_entry_pts=4.5 | pre60_move_pts=13.75 | dist_from_day_high_pts=11.75 | dist_from_day_low_pts=25.5 | after60_move_pts=20.5 | target_hit_after_exit=False
- date=2025-12-11 | entry_et=10:35 | side=long | level= | kind= | entry=6876.0 | stop=6862.0 | target=6988.0 | risk_ticks=56.0 | target_ticks=448.0 | exit=stop | exit_et=10:50 | mins_in_trade=15.8 | qty=2 | pnl=-145.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=56.0 | mfe_ticks=14.0 | heat_before_1R_ticks=75.0 | clean_entry=False | max_fav_by_close_ticks=133.0 | close_vs_entry_ticks=108.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-57.0 | better_entry_30m_ticks=75.0 | best_exit_before_stop_ticks=14.0 | best_exit_et=10:39 | exit_capture_pct=-407.0 | next_level=4H 12-11 06:00 high | next_level_ticks=4.0 | trade=2025-12-11 10:35 long | trigger_et=10:25 | limit_placed_et=10:25 | fill_et=10:35 | wait_mins=10.0 | C=0.34 | swing=6875.25 | S=14.0 | str_h1=0.0 | str_h2=-0.62 | str_h3=0.37 | str_l1=0.5 | str_l2=1.0 | str_l3=0.34 | str_k1=1.0 | str_k2=-0.74 | str_k3=-0.25 | tp_level= | tp_index= | exit_price=6861.75 | risk_usd=140.0 | target_r=8.0 | r_result=-1.04 | mfe_r=0.25 | mae_r=1.0 | giveback_r=1.27 | day_open_to_entry_pts=8.0 | pre60_move_pts=11.0 | dist_from_day_high_pts=8.75 | dist_from_day_low_pts=38.0 | after60_move_pts=24.75 | target_hit_after_exit=False
- date=2026-02-10 | entry_et=10:00 | side=long | level= | kind= | entry=6997.5 | stop=6970.0 | target=7217.5 | risk_ticks=110.0 | target_ticks=880.0 | exit=stop | exit_et=13:52 | mins_in_trade=232.0 | qty=1 | pnl=-140.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=110.0 | mfe_ticks=36.0 | heat_before_1R_ticks=140.0 | clean_entry=False | max_fav_by_close_ticks=36.0 | close_vs_entry_ticks=-134.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-111.0 | better_entry_30m_ticks=41.0 | best_exit_before_stop_ticks=36.0 | best_exit_et=10:31 | exit_capture_pct=-308.0 | next_level=4H 02-09 14:00 high | next_level_ticks=12.0 | trade=2026-02-10 10:00 long | trigger_et=10:00 | limit_placed_et=10:00 | fill_et=10:00 | wait_mins=0.0 | C=0.51 | swing=6996.5 | S=27.5 | str_h1=-0.2 | str_h2=0.25 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.41 | str_k1=1.0 | str_k2=-0.75 | str_k3=-0.46 | tp_level= | tp_index= | exit_price=6969.75 | risk_usd=137.5 | target_r=8.0 | r_result=-1.02 | mfe_r=0.33 | mae_r=1.0 | giveback_r=1.34 | day_open_to_entry_pts=7.75 | pre60_move_pts=13.0 | dist_from_day_high_pts=4.75 | dist_from_day_low_pts=22.5 | after60_move_pts=12.5 | target_hit_after_exit=False
- date=2026-07-31 | entry_et=09:37 | side=long | level= | kind= | entry=7506.5 | stop=7479.0 | target=7726.5 | risk_ticks=110.0 | target_ticks=880.0 | exit=stop | exit_et=09:45 | mins_in_trade=7.9 | qty=1 | pnl=-140.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=112.0 | mfe_ticks=11.0 | heat_before_1R_ticks=316.0 | clean_entry=False | max_fav_by_close_ticks=138.0 | close_vs_entry_ticks=125.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-111.0 | better_entry_30m_ticks=260.0 | best_exit_before_stop_ticks=11.0 | best_exit_et=09:38 | exit_capture_pct=-1009.0 | next_level=4H 07-30 22:00 high | next_level_ticks=17.0 | trade=2026-07-31 09:37 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:37 | wait_mins=2.8 | C=0.37 | swing=7511.5 | S=27.5 | str_h1=0.0 | str_h2=0.66 | str_h3=0.38 | str_l1=0.5 | str_l2=1.0 | str_l3=-0.17 | str_k1=1.0 | str_k2=-0.77 | str_k3=-0.41 | tp_level= | tp_index= | exit_price=7478.75 | risk_usd=137.5 | target_r=8.0 | r_result=-1.02 | mfe_r=0.1 | mae_r=1.02 | giveback_r=1.11 | day_open_to_entry_pts=7.5 | pre60_move_pts=26.25 | dist_from_day_high_pts=9.0 | dist_from_day_low_pts=8.75 | after60_move_pts=3.75 | target_hit_after_exit=False
- date=2026-10-15 | entry_et=10:00 | side=short | level= | kind= | entry=7728.5 | stop=7756.0 | target=7508.5 | risk_ticks=110.0 | target_ticks=880.0 | exit=stop | exit_et=10:38 | mins_in_trade=38.8 | qty=1 | pnl=-140.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=112.0 | mfe_ticks=4.0 | heat_before_1R_ticks=293.0 | clean_entry=False | max_fav_by_close_ticks=4.0 | close_vs_entry_ticks=-259.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-111.0 | better_entry_30m_ticks=99.0 | best_exit_before_stop_ticks=4.0 | best_exit_et=10:00 | exit_capture_pct=-2775.0 | next_level=4H 10-15 06:00 low | next_level_ticks=45.0 | trade=2026-10-15 10:00 short | trigger_et=09:55 | limit_placed_et=09:55 | fill_et=10:00 | wait_mins=5.1 | C=0.52 | swing=7728.75 | S=27.5 | str_h1=0.2 | str_h2=0.74 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.31 | str_k1=1.0 | str_k2=-0.99 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7756.25 | risk_usd=137.5 | target_r=8.0 | r_result=-1.02 | mfe_r=0.04 | mae_r=1.02 | giveback_r=1.05 | day_open_to_entry_pts=7.25 | pre60_move_pts=26.25 | dist_from_day_high_pts=19.25 | dist_from_day_low_pts=11.25 | after60_move_pts=3.25 | target_hit_after_exit=False

## Discrepancy audit

```
pnl_mismatch                       v5_blend__own    0
pnl_mismatch                       v7_buffer__own   0
pnl_mismatch                       v7_deep100__own  0
pnl_mismatch                       v7_deep75__own   0
pnl_mismatch                       v7_guard__own    0
pnl_mismatch                       v7_run8__own     0
pnl_mismatch                       v7_stop5m__own   0
pnl_mismatch                       v7_tp6__own      0
pnl_mismatch                       v7_tp8__own      0
limit_fill_not_at_limit            v5_blend__own    0
limit_fill_not_at_limit            v7_buffer__own   0
limit_fill_not_at_limit            v7_deep100__own  0
limit_fill_not_at_limit            v7_deep75__own   0
limit_fill_not_at_limit            v7_guard__own    0
limit_fill_not_at_limit            v7_run8__own     0
limit_fill_not_at_limit            v7_stop5m__own   0
limit_fill_not_at_limit            v7_tp6__own      0
limit_fill_not_at_limit            v7_tp8__own      0
stop_slippage_exceeded             v5_blend__own    0
stop_slippage_exceeded             v7_buffer__own   0
stop_slippage_exceeded             v7_deep100__own  0
stop_slippage_exceeded             v7_deep75__own   0
stop_slippage_exceeded             v7_guard__own    0
stop_slippage_exceeded             v7_run8__own     0
stop_slippage_exceeded             v7_stop5m__own   0
stop_slippage_exceeded             v7_tp6__own      0
stop_slippage_exceeded             v7_tp8__own      0
loss_over_cap                      v5_blend__own    0
loss_over_cap                      v7_buffer__own   0
loss_over_cap                      v7_deep100__own  0
loss_over_cap                      v7_deep75__own   0
loss_over_cap                      v7_guard__own    0
loss_over_cap                      v7_run8__own     0
loss_over_cap                      v7_stop5m__own   0
loss_over_cap                      v7_tp6__own      0
loss_over_cap                      v7_tp8__own      0
target_closer_than_min_r           v5_blend__own    0
target_closer_than_min_r           v7_buffer__own   0
target_closer_than_min_r           v7_deep100__own  0
target_closer_than_min_r           v7_deep75__own   0
target_closer_than_min_r           v7_guard__own    0
target_closer_than_min_r           v7_run8__own     0
target_closer_than_min_r           v7_stop5m__own   0
target_closer_than_min_r           v7_tp6__own      0
target_closer_than_min_r           v7_tp8__own      0
trigger_outside_killzone           v5_blend__own    0
trigger_outside_killzone           v7_buffer__own   0
trigger_outside_killzone           v7_deep100__own  0
trigger_outside_killzone           v7_deep75__own   0
trigger_outside_killzone           v7_guard__own    0
trigger_outside_killzone           v7_run8__own     0
trigger_outside_killzone           v7_stop5m__own   0
trigger_outside_killzone           v7_tp6__own      0
trigger_outside_killzone           v7_tp8__own      0
fill_outside_killzone              v5_blend__own    2
fill_outside_killzone              v7_buffer__own   2
fill_outside_killzone              v7_deep100__own  2
fill_outside_killzone              v7_deep75__own   1
fill_outside_killzone              v7_guard__own    2
fill_outside_killzone              v7_run8__own     2
fill_outside_killzone              v7_stop5m__own   3
fill_outside_killzone              v7_tp6__own      2
fill_outside_killzone              v7_tp8__own      2
entry_at_or_after_flatten          v5_blend__own    0
entry_at_or_after_flatten          v7_buffer__own   0
entry_at_or_after_flatten          v7_deep100__own  0
entry_at_or_after_flatten          v7_deep75__own   0
entry_at_or_after_flatten          v7_guard__own    0
entry_at_or_after_flatten          v7_run8__own     0
entry_at_or_after_flatten          v7_stop5m__own   0
entry_at_or_after_flatten          v7_tp6__own      0
entry_at_or_after_flatten          v7_tp8__own      0
flatten_exit_off_time              v5_blend__own    0
flatten_exit_off_time              v7_buffer__own   0
flatten_exit_off_time              v7_deep100__own  0
flatten_exit_off_time              v7_deep75__own   0
flatten_exit_off_time              v7_guard__own    0
flatten_exit_off_time              v7_run8__own     0
flatten_exit_off_time              v7_stop5m__own   0
flatten_exit_off_time              v7_tp6__own      0
flatten_exit_off_time              v7_tp8__own      0
over_max_trades_per_day            v5_blend__own    0
over_max_trades_per_day            v7_buffer__own   0
over_max_trades_per_day            v7_deep100__own  0
over_max_trades_per_day            v7_deep75__own   0
over_max_trades_per_day            v7_guard__own    0
over_max_trades_per_day            v7_run8__own     0
over_max_trades_per_day            v7_stop5m__own   0
over_max_trades_per_day            v7_tp6__own      0
over_max_trades_per_day            v7_tp8__own      0
after_daily_loss_limit             v5_blend__own    0
after_daily_loss_limit             v7_buffer__own   0
after_daily_loss_limit             v7_deep100__own  0
after_daily_loss_limit             v7_deep75__own   0
after_daily_loss_limit             v7_guard__own    0
after_daily_loss_limit             v7_run8__own     0
after_daily_loss_limit             v7_stop5m__own   0
after_daily_loss_limit             v7_tp6__own      0
after_daily_loss_limit             v7_tp8__own      0
c_gate_violated                    v5_blend__own    0
c_gate_violated                    v7_buffer__own   0
c_gate_violated                    v7_deep100__own  0
c_gate_violated                    v7_deep75__own   0
c_gate_violated                    v7_guard__own    0
c_gate_violated                    v7_run8__own     0
c_gate_violated                    v7_stop5m__own   0
c_gate_violated                    v7_tp6__own      0
c_gate_violated                    v7_tp8__own      0
entry_without_exit                 v5_blend__own    0
entry_without_exit                 v7_buffer__own   0
entry_without_exit                 v7_deep100__own  0
entry_without_exit                 v7_deep75__own   0
entry_without_exit                 v7_guard__own    0
entry_without_exit                 v7_run8__own     0
entry_without_exit                 v7_stop5m__own   0
entry_without_exit                 v7_tp6__own      0
entry_without_exit                 v7_tp8__own      0
exit_without_entry                 v5_blend__own    0
exit_without_entry                 v7_buffer__own   0
exit_without_entry                 v7_deep100__own  0
exit_without_entry                 v7_deep75__own   0
exit_without_entry                 v7_guard__own    0
exit_without_entry                 v7_run8__own     0
exit_without_entry                 v7_stop5m__own   0
exit_without_entry                 v7_tp6__own      0
exit_without_entry                 v7_tp8__own      0
overlapping_positions              v5_blend__own    0
overlapping_positions              v7_buffer__own   0
overlapping_positions              v7_deep100__own  0
overlapping_positions              v7_deep75__own   0
overlapping_positions              v7_guard__own    0
overlapping_positions              v7_run8__own     0
overlapping_positions              v7_stop5m__own   0
overlapping_positions              v7_tp6__own      0
overlapping_positions              v7_tp8__own      0
qty_not_risk_sized                 v5_blend__own    0
qty_not_risk_sized                 v7_buffer__own   0
qty_not_risk_sized                 v7_deep100__own  0
qty_not_risk_sized                 v7_deep75__own   0
qty_not_risk_sized                 v7_guard__own    0
qty_not_risk_sized                 v7_run8__own     0
qty_not_risk_sized                 v7_stop5m__own   0
qty_not_risk_sized                 v7_tp6__own      0
qty_not_risk_sized                 v7_tp8__own      0
signal_side_mismatch               v5_blend__own    0
signal_side_mismatch               v7_buffer__own   0
signal_side_mismatch               v7_deep100__own  0
signal_side_mismatch               v7_deep75__own   0
signal_side_mismatch               v7_guard__own    0
signal_side_mismatch               v7_run8__own     0
signal_side_mismatch               v7_stop5m__own   0
signal_side_mismatch               v7_tp6__own      0
signal_side_mismatch               v7_tp8__own      0
cross_model_plan_differs           all              702
```
