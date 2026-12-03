# Trade analysis

## v5_blend_f1515__own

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

## v5_robust_f1515__own

54 trades, net $2,712, win 59%, PF 2.46, avg R 0.49

### by exit
```
          n  win%    net$   avg$  avgR    PF
exit                                        
flatten  34    76  2016.0   59.3  0.54  8.48
stop     14     0 -1592.0 -113.7 -1.03  0.00
target    6   100  2287.0  381.2  3.74   inf
```

### by hour
```
       n  win%    net$   avg$  avgR    PF
hour                                     
09    17    53  1570.0   92.4  0.88  3.07
10    20    65   690.0   34.5  0.34  1.92
11     2     0  -157.0  -78.4 -0.90  0.00
13     3    67   304.0  101.4  1.10  3.48
14    10    70   301.0   30.1  0.32  5.41
15     2    50     3.0    1.6  0.02  1.42
```

### by side
```
        n  win%    net$  avg$  avgR    PF
side                                     
long   34    68  2536.0  74.6  0.69  3.86
short  20    45   176.0   8.8  0.15  1.18
```

### by C_tercile
```
            n  win%    net$  avg$  avgR    PF
C_tercile                                    
low        18    61   631.0  35.1  0.28  2.30
mid        18    56  1011.0  56.2  0.49  2.57
high       18    61  1069.0  59.4  0.69  2.46
```

### by with_day_move
```
                n  win%    net$  avg$  avgR    PF
with_day_move                                    
False           2     0  -133.0 -66.5 -0.57  0.00
True           52    62  2844.0  54.7  0.53  2.65
```

### by wait_bin
```
           n  win%   net$  avg$  avgR     PF
wait_bin                                    
<=2m      18    72  924.0  51.3  0.50   4.30
2-5m      14    57  694.0  49.6  0.56   2.19
5-10m     10    60  585.0  58.5  0.57   2.23
10-20m     9    33  296.0  32.9  0.23   1.58
20-30m     3    67  212.0  70.6  0.62  21.66
```

### by weekday
```
            n  win%    net$   avg$  avgR     PF
weekday                                        
Friday      9    78   596.0   66.3  0.84   3.48
Monday      8    75  1428.0  178.5  1.53  18.47
Thursday    9    67    99.0   11.0  0.21   1.25
Tuesday    14    50   240.0   17.1  0.08   1.39
Wednesday  14    43   348.0   24.9  0.26   1.67
```

### lead-up medians, winners (32) vs losers (22)
```
                        winners  losers
day_open_to_entry_pts     10.38    7.62
pre60_move_pts            11.38   12.25
dist_from_day_high_pts     7.75    9.75
dist_from_day_low_pts     20.75   10.62
wait_mins                  2.85    5.05
C                          0.39    0.39
risk_usd                 111.88  105.62
target_r                   4.00    4.00
heat_before_1R_ticks      23.50   83.50
```

### best 5 trades
- date=2026-08-03 | entry_et=09:40 | side=long | level= | kind= | entry=7565.0 | stop=7552.75 | target=7614.0 | risk_ticks=49.0 | target_ticks=196.0 | exit=target | exit_et=12:16 | mins_in_trade=156.2 | qty=2 | pnl=474.5 | partial_qty=1 | partial_pnl=231.0 | mae_ticks=16.0 | mfe_ticks=197.0 | heat_before_1R_ticks=16.0 | clean_entry=False | max_fav_by_close_ticks=291.0 | close_vs_entry_ticks=256.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=191.0 | better_entry_30m_ticks=16.0 | best_exit_before_stop_ticks=291.0 | best_exit_et=15:02 | exit_capture_pct=66 | next_level=4H 08-03 02:00 high | next_level_ticks=4.0 | trade=2026-08-03 09:40 long | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:40 | wait_mins=0.3 | C=0.45 | swing=7566.25 | S=12.25 | str_h1=-0.2 | str_h2=0.46 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.39 | str_k1=1.0 | str_k2=-0.84 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7614.0 | risk_usd=122.5 | target_r=4.0 | r_result=3.87 | mfe_r=4.02 | mae_r=0.33 | giveback_r=0.12 | day_open_to_entry_pts=18.75 | pre60_move_pts=7.0 | dist_from_day_high_pts=6.0 | dist_from_day_low_pts=22.25 | after60_move_pts=4.5 | target_hit_after_exit=
- date=2026-05-05 | entry_et=09:43 | side=long | level= | kind= | entry=7268.0 | stop=7259.75 | target=7301.0 | risk_ticks=33.0 | target_ticks=132.0 | exit=flatten | exit_et=15:15 | mins_in_trade=331.2 | qty=3 | pnl=450.5 | partial_qty=2 | partial_pnl=309.5 | mae_ticks=5.0 | mfe_ticks=126.0 | heat_before_1R_ticks=4.0 | clean_entry=True | max_fav_by_close_ticks=127.0 | close_vs_entry_ticks=75.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=121.33 | better_entry_30m_ticks=4.0 | best_exit_before_stop_ticks=127.0 | best_exit_et=15:25 | exit_capture_pct=96 | next_level=4H 05-04 10:00 high | next_level_ticks=12.0 | trade=2026-05-05 09:43 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:43 | wait_mins=8.8 | C=0.41 | swing=7269.0 | S=8.25 | str_h1=0.2 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.31 | str_k1=1.0 | str_k2=-1.0 | str_k3=-0.44 | tp_level= | tp_index= | exit_price=7296.5 | risk_usd=123.75 | target_r=4.0 | r_result=3.64 | mfe_r=3.82 | mae_r=0.15 | giveback_r=0.14 | day_open_to_entry_pts=0.5 | pre60_move_pts=8.25 | dist_from_day_high_pts=6.0 | dist_from_day_low_pts=3.75 | after60_move_pts=3.25 | target_hit_after_exit=
- date=2026-09-21 | entry_et=10:05 | side=long | level= | kind= | entry=7770.25 | stop=7762.5 | target=7801.25 | risk_ticks=31.0 | target_ticks=124.0 | exit=target | exit_et=11:38 | mins_in_trade=92.8 | qty=3 | pnl=443.0 | partial_qty=2 | partial_pnl=289.5 | mae_ticks=10.0 | mfe_ticks=125.0 | heat_before_1R_ticks=10.0 | clean_entry=False | max_fav_by_close_ticks=308.0 | close_vs_entry_ticks=259.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=119.33 | better_entry_30m_ticks=10.0 | best_exit_before_stop_ticks=308.0 | best_exit_et=15:39 | exit_capture_pct=39 | next_level=4H 09-21 06:00 high | next_level_ticks=19.0 | trade=2026-09-21 10:05 long | trigger_et=09:55 | limit_placed_et=09:55 | fill_et=10:05 | wait_mins=10.4 | C=0.32 | swing=7771.25 | S=7.75 | str_h1=-0.2 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.65 | str_k1=0.0 | str_k2=-0.98 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7801.25 | risk_usd=116.25 | target_r=4.0 | r_result=3.81 | mfe_r=4.03 | mae_r=0.32 | giveback_r=0.18 | day_open_to_entry_pts=9.75 | pre60_move_pts=11.0 | dist_from_day_high_pts=5.75 | dist_from_day_low_pts=12.0 | after60_move_pts=23.5 | target_hit_after_exit=
- date=2026-06-29 | entry_et=09:37 | side=long | level= | kind= | entry=7461.75 | stop=7454.75 | target=7489.75 | risk_ticks=28.0 | target_ticks=112.0 | exit=target | exit_et=09:53 | mins_in_trade=16.2 | qty=3 | pnl=400.5 | partial_qty=2 | partial_pnl=262.0 | mae_ticks=6.0 | mfe_ticks=113.0 | heat_before_1R_ticks=6.0 | clean_entry=False | max_fav_by_close_ticks=161.0 | close_vs_entry_ticks=123.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=108.0 | better_entry_30m_ticks=80.0 | best_exit_before_stop_ticks=113.0 | best_exit_et=09:53 | exit_capture_pct=96 | next_level=4H 06-29 02:00 high | next_level_ticks=8.0 | trade=2026-06-29 09:37 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:37 | wait_mins=2.2 | C=0.41 | swing=7469.25 | S=7.0 | str_h1=-0.2 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.78 | str_k1=1.0 | str_k2=-0.97 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7489.75 | risk_usd=105.0 | target_r=4.0 | r_result=3.81 | mfe_r=4.04 | mae_r=0.21 | giveback_r=0.18 | day_open_to_entry_pts=4.5 | pre60_move_pts=11.5 | dist_from_day_high_pts=17.25 | dist_from_day_low_pts=17.25 | after60_move_pts=-3.75 | target_hit_after_exit=
- date=2026-01-21 | entry_et=13:57 | side=long | level= | kind= | entry=6861.5 | stop=6842.0 | target=6939.5 | risk_ticks=78.0 | target_ticks=312.0 | exit=target | exit_et=14:48 | mins_in_trade=50.8 | qty=1 | pnl=388.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=25.0 | mfe_ticks=313.0 | heat_before_1R_ticks=25.0 | clean_entry=False | max_fav_by_close_ticks=335.0 | close_vs_entry_ticks=196.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=312.0 | better_entry_30m_ticks=25.0 | best_exit_before_stop_ticks=335.0 | best_exit_et=15:00 | exit_capture_pct=93 | next_level=4H 01-19 22:00 low | next_level_ticks=69.0 | trade=2026-01-21 13:57 long | trigger_et=13:50 | limit_placed_et=13:50 | fill_et=13:57 | wait_mins=7.3 | C=0.41 | swing=6866.25 | S=19.5 | str_h1=-0.2 | str_h2=0.46 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.46 | str_k1=1.0 | str_k2=-0.13 | str_k3=-0.29 | tp_level= | tp_index= | exit_price=6939.5 | risk_usd=97.5 | target_r=4.0 | r_result=3.98 | mfe_r=4.01 | mae_r=0.32 | giveback_r=0.01 | day_open_to_entry_pts=8.75 | pre60_move_pts=17.75 | dist_from_day_high_pts=47.25 | dist_from_day_low_pts=24.25 | after60_move_pts=5.75 | target_hit_after_exit=

### worst 5 trades
- date=2026-02-10 | entry_et=10:00 | side=long | level= | kind= | entry=6997.5 | stop=6970.0 | target=7107.5 | risk_ticks=110.0 | target_ticks=440.0 | exit=stop | exit_et=13:52 | mins_in_trade=232.0 | qty=1 | pnl=-140.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=110.0 | mfe_ticks=36.0 | heat_before_1R_ticks=140.0 | clean_entry=False | max_fav_by_close_ticks=36.0 | close_vs_entry_ticks=-134.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-111.0 | better_entry_30m_ticks=41.0 | best_exit_before_stop_ticks=36.0 | best_exit_et=10:31 | exit_capture_pct=-308 | next_level=4H 02-09 14:00 high | next_level_ticks=12.0 | trade=2026-02-10 10:00 long | trigger_et=10:00 | limit_placed_et=10:00 | fill_et=10:00 | wait_mins=0.0 | C=0.49 | swing=6996.5 | S=27.5 | str_h1=-0.2 | str_h2=0.25 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.41 | str_k1=1.0 | str_k2=-0.75 | str_k3=-0.46 | tp_level= | tp_index= | exit_price=6969.75 | risk_usd=137.5 | target_r=4.0 | r_result=-1.02 | mfe_r=0.33 | mae_r=1.0 | giveback_r=1.34 | day_open_to_entry_pts=7.75 | pre60_move_pts=13.0 | dist_from_day_high_pts=4.75 | dist_from_day_low_pts=22.5 | after60_move_pts=12.5 | target_hit_after_exit=False
- date=2026-10-15 | entry_et=10:00 | side=short | level= | kind= | entry=7728.5 | stop=7756.0 | target=7618.5 | risk_ticks=110.0 | target_ticks=440.0 | exit=stop | exit_et=10:38 | mins_in_trade=38.8 | qty=1 | pnl=-140.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=112.0 | mfe_ticks=4.0 | heat_before_1R_ticks=293.0 | clean_entry=False | max_fav_by_close_ticks=4.0 | close_vs_entry_ticks=-259.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-111.0 | better_entry_30m_ticks=99.0 | best_exit_before_stop_ticks=4.0 | best_exit_et=10:00 | exit_capture_pct=-2775 | next_level=4H 10-15 06:00 low | next_level_ticks=45.0 | trade=2026-10-15 10:00 short | trigger_et=09:55 | limit_placed_et=09:55 | fill_et=10:00 | wait_mins=5.1 | C=0.49 | swing=7728.75 | S=27.5 | str_h1=0.2 | str_h2=0.74 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.31 | str_k1=1.0 | str_k2=-0.99 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7756.25 | risk_usd=137.5 | target_r=4.0 | r_result=-1.02 | mfe_r=0.04 | mae_r=1.02 | giveback_r=1.05 | day_open_to_entry_pts=7.25 | pre60_move_pts=26.25 | dist_from_day_high_pts=19.25 | dist_from_day_low_pts=11.25 | after60_move_pts=3.25 | target_hit_after_exit=False
- date=2026-03-13 | entry_et=09:50 | side=long | level= | kind= | entry=6724.5 | stop=6697.25 | target=6833.5 | risk_ticks=109.0 | target_ticks=436.0 | exit=stop | exit_et=10:17 | mins_in_trade=27.3 | qty=1 | pnl=-139.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=109.0 | mfe_ticks=33.0 | heat_before_1R_ticks=390.0 | clean_entry=False | max_fav_by_close_ticks=33.0 | close_vs_entry_ticks=-362.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-110.0 | better_entry_30m_ticks=133.0 | best_exit_before_stop_ticks=33.0 | best_exit_et=09:54 | exit_capture_pct=-333 | next_level=4H 03-12 10:00 high | next_level_ticks=19.0 | trade=2026-03-13 09:50 long | trigger_et=09:45 | limit_placed_et=09:45 | fill_et=09:50 | wait_mins=5.0 | C=0.38 | swing=6725.25 | S=27.25 | str_h1=-0.6 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.39 | str_k1=1.0 | str_k2=-0.99 | str_k3=-0.15 | tp_level= | tp_index= | exit_price=6697.0 | risk_usd=136.25 | target_r=4.0 | r_result=-1.02 | mfe_r=0.3 | mae_r=1.0 | giveback_r=1.31 | day_open_to_entry_pts=18.0 | pre60_move_pts=10.75 | dist_from_day_high_pts=13.0 | dist_from_day_low_pts=21.25 | after60_move_pts=19.5 | target_hit_after_exit=False
- date=2026-04-16 | entry_et=10:06 | side=short | level= | kind= | entry=7058.0 | stop=7071.25 | target=7017.25 | risk_ticks=53.0 | target_ticks=163.0 | exit=stop | exit_et=11:09 | mins_in_trade=62.6 | qty=2 | pnl=-138.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=53.0 | mfe_ticks=41.0 | heat_before_1R_ticks=124.0 | clean_entry=False | max_fav_by_close_ticks=41.0 | close_vs_entry_ticks=-80.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-54.0 | better_entry_30m_ticks=18.0 | best_exit_before_stop_ticks=41.0 | best_exit_et=10:23 | exit_capture_pct=-132 | next_level=4H 04-15 18:00 low | next_level_ticks=10.0 | trade=2026-04-16 10:06 short | trigger_et=09:55 | limit_placed_et=09:55 | fill_et=10:06 | wait_mins=11.7 | C=0.42 | swing=7059.0 | S=13.25 | str_h1=-0.6 | str_h2=-0.38 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.58 | str_k1=1.0 | str_k2=-0.98 | str_k3=-0.36 | tp_level=7017.25 | tp_index=0.0 | exit_price=7071.5 | risk_usd=132.5 | target_r=3.08 | r_result=-1.04 | mfe_r=0.77 | mae_r=1.0 | giveback_r=1.79 | day_open_to_entry_pts=13.5 | pre60_move_pts=21.0 | dist_from_day_high_pts=16.0 | dist_from_day_low_pts=11.5 | after60_move_pts=4.0 | target_hit_after_exit=False
- date=2026-09-22 | entry_et=09:40 | side=long | level= | kind= | entry=7841.5 | stop=7833.5 | target=7873.5 | risk_ticks=32.0 | target_ticks=128.0 | exit=stop | exit_et=09:56 | mins_in_trade=16.2 | qty=3 | pnl=-128.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=32.0 | mfe_ticks=16.0 | heat_before_1R_ticks=77.0 | clean_entry=False | max_fav_by_close_ticks=21.0 | close_vs_entry_ticks=-5.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-33.0 | better_entry_30m_ticks=33.0 | best_exit_before_stop_ticks=16.0 | best_exit_et=09:41 | exit_capture_pct=-206 | next_level=4H 09-22 02:00 high | next_level_ticks=6.0 | trade=2026-09-22 09:40 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:40 | wait_mins=5.6 | C=0.57 | swing=7842.75 | S=8.0 | str_h1=-0.2 | str_h2=0.08 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=1.0 | str_k1=1.0 | str_k2=-0.88 | str_k3=-0.4 | tp_level= | tp_index= | exit_price=7833.25 | risk_usd=120.0 | target_r=4.0 | r_result=-1.07 | mfe_r=0.5 | mae_r=1.0 | giveback_r=1.53 | day_open_to_entry_pts=4.5 | pre60_move_pts=5.25 | dist_from_day_high_pts=7.0 | dist_from_day_low_pts=6.0 | after60_move_pts=12.5 | target_hit_after_exit=False

## v5_focus_f1515__own

46 trades, net $2,714, win 57%, PF 2.85, avg R 0.59

### by exit
```
          n  win%    net$   avg$  avgR    PF
exit                                        
flatten  31    68  2049.0   66.1  0.60  8.35
stop     10     0 -1186.0 -118.6 -1.03  0.00
target    5   100  1850.0  370.1  3.74   inf
```

### by hour
```
       n  win%    net$   avg$  avgR    PF
hour                                     
09    14    71  2130.0  152.1  1.49  5.59
10    16    56    42.0    2.6  0.05  1.06
11     2     0  -157.0  -78.4 -0.90  0.00
13     2   100   427.0  213.5  2.16   inf
14    11    45   280.0   25.4  0.25  3.43
15     1     0    -8.0   -7.8 -0.06  0.00
```

### by side
```
        n  win%    net$  avg$  avgR    PF
side                                     
long   28    64  2386.0  85.2  0.81  4.17
short  18    44   328.0  18.2  0.24  1.46
```

### by C_tercile
```
            n  win%    net$  avg$  avgR    PF
C_tercile                                    
low        16    62  1036.0  64.8  0.57  3.79
mid        15    60  1162.0  77.4  0.79  3.96
high       15    47   516.0  34.4  0.39  1.74
```

### by with_day_move
```
                n  win%    net$  avg$  avgR    PF
with_day_move                                    
True           46    57  2714.0  59.0  0.59  2.85
```

### by wait_bin
```
           n  win%   net$   avg$  avgR    PF
wait_bin                                    
<=2m      15    67  951.0   63.4  0.61  5.23
2-5m       8    75  960.0  120.0  1.32  4.99
5-10m      9    67  842.0   93.5  0.85  3.35
10-20m    13    23 -106.0   -8.2 -0.09  0.83
20-30m     1   100   68.0   68.5  0.69   inf
```

### by weekday
```
            n  win%    net$   avg$  avgR     PF
weekday                                        
Friday     10    70   588.0   58.8  0.74   3.30
Monday      6    67  1015.0  169.2  1.49  57.39
Thursday    6    50   -34.0   -5.7  0.08   0.88
Tuesday    13    46   529.0   40.7  0.33   1.96
Wednesday  11    55   617.0   56.1  0.53   2.77
```

### lead-up medians, winners (26) vs losers (20)
```
                        winners  losers
day_open_to_entry_pts     11.00   14.88
pre60_move_pts            12.50   13.25
dist_from_day_high_pts     7.75   13.12
dist_from_day_low_pts     17.50   13.38
wait_mins                  3.25    7.95
C                          0.67    0.69
risk_usd                 107.50  101.88
target_r                   4.00    4.00
heat_before_1R_ticks      29.50   72.50
```

### best 5 trades
- date=2026-08-03 | entry_et=09:40 | side=long | level= | kind= | entry=7565.0 | stop=7552.75 | target=7614.0 | risk_ticks=49.0 | target_ticks=196.0 | exit=target | exit_et=12:16 | mins_in_trade=156.2 | qty=2 | pnl=474.5 | partial_qty=1 | partial_pnl=231.0 | mae_ticks=16.0 | mfe_ticks=197.0 | heat_before_1R_ticks=16.0 | clean_entry=False | max_fav_by_close_ticks=291.0 | close_vs_entry_ticks=256.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=191.0 | better_entry_30m_ticks=16.0 | best_exit_before_stop_ticks=291.0 | best_exit_et=15:02 | exit_capture_pct=66 | next_level=4H 08-03 02:00 high | next_level_ticks=4.0 | trade=2026-08-03 09:40 long | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:40 | wait_mins=0.3 | C=0.85 | swing=7566.25 | S=12.25 | str_h1=-0.2 | str_h2=0.46 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.39 | str_k1=1.0 | str_k2=-0.84 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7614.0 | risk_usd=122.5 | target_r=4.0 | r_result=3.87 | mfe_r=4.02 | mae_r=0.33 | giveback_r=0.12 | day_open_to_entry_pts=18.75 | pre60_move_pts=7.0 | dist_from_day_high_pts=6.0 | dist_from_day_low_pts=22.25 | after60_move_pts=4.5 | target_hit_after_exit=
- date=2026-05-05 | entry_et=09:43 | side=long | level= | kind= | entry=7268.0 | stop=7259.75 | target=7301.0 | risk_ticks=33.0 | target_ticks=132.0 | exit=flatten | exit_et=15:15 | mins_in_trade=331.2 | qty=3 | pnl=450.5 | partial_qty=2 | partial_pnl=309.5 | mae_ticks=5.0 | mfe_ticks=126.0 | heat_before_1R_ticks=4.0 | clean_entry=True | max_fav_by_close_ticks=127.0 | close_vs_entry_ticks=75.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=121.33 | better_entry_30m_ticks=4.0 | best_exit_before_stop_ticks=127.0 | best_exit_et=15:25 | exit_capture_pct=96 | next_level=4H 05-04 10:00 high | next_level_ticks=12.0 | trade=2026-05-05 09:43 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:43 | wait_mins=8.8 | C=0.63 | swing=7269.0 | S=8.25 | str_h1=0.2 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.31 | str_k1=1.0 | str_k2=-1.0 | str_k3=-0.44 | tp_level= | tp_index= | exit_price=7296.5 | risk_usd=123.75 | target_r=4.0 | r_result=3.64 | mfe_r=3.82 | mae_r=0.15 | giveback_r=0.14 | day_open_to_entry_pts=0.5 | pre60_move_pts=8.25 | dist_from_day_high_pts=6.0 | dist_from_day_low_pts=3.75 | after60_move_pts=3.25 | target_hit_after_exit=
- date=2026-06-29 | entry_et=09:37 | side=long | level= | kind= | entry=7461.75 | stop=7454.75 | target=7489.75 | risk_ticks=28.0 | target_ticks=112.0 | exit=target | exit_et=09:53 | mins_in_trade=16.2 | qty=3 | pnl=400.5 | partial_qty=2 | partial_pnl=262.0 | mae_ticks=6.0 | mfe_ticks=113.0 | heat_before_1R_ticks=6.0 | clean_entry=False | max_fav_by_close_ticks=161.0 | close_vs_entry_ticks=123.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=108.0 | better_entry_30m_ticks=80.0 | best_exit_before_stop_ticks=113.0 | best_exit_et=09:53 | exit_capture_pct=96 | next_level=4H 06-29 02:00 high | next_level_ticks=8.0 | trade=2026-06-29 09:37 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:37 | wait_mins=2.2 | C=0.74 | swing=7469.25 | S=7.0 | str_h1=-0.2 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.78 | str_k1=1.0 | str_k2=-0.97 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7489.75 | risk_usd=105.0 | target_r=4.0 | r_result=3.81 | mfe_r=4.04 | mae_r=0.21 | giveback_r=0.18 | day_open_to_entry_pts=4.5 | pre60_move_pts=11.5 | dist_from_day_high_pts=17.25 | dist_from_day_low_pts=17.25 | after60_move_pts=-3.75 | target_hit_after_exit=
- date=2026-01-21 | entry_et=13:57 | side=long | level= | kind= | entry=6861.5 | stop=6842.0 | target=6939.5 | risk_ticks=78.0 | target_ticks=312.0 | exit=target | exit_et=14:48 | mins_in_trade=50.8 | qty=1 | pnl=388.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=25.0 | mfe_ticks=313.0 | heat_before_1R_ticks=25.0 | clean_entry=False | max_fav_by_close_ticks=335.0 | close_vs_entry_ticks=196.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=312.0 | better_entry_30m_ticks=25.0 | best_exit_before_stop_ticks=335.0 | best_exit_et=15:00 | exit_capture_pct=93 | next_level=4H 01-19 22:00 low | next_level_ticks=69.0 | trade=2026-01-21 13:57 long | trigger_et=13:50 | limit_placed_et=13:50 | fill_et=13:57 | wait_mins=7.3 | C=0.66 | swing=6866.25 | S=19.5 | str_h1=-0.2 | str_h2=0.46 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.46 | str_k1=1.0 | str_k2=-0.13 | str_k3=-0.29 | tp_level= | tp_index= | exit_price=6939.5 | risk_usd=97.5 | target_r=4.0 | r_result=3.98 | mfe_r=4.01 | mae_r=0.32 | giveback_r=0.01 | day_open_to_entry_pts=8.75 | pre60_move_pts=17.75 | dist_from_day_high_pts=47.25 | dist_from_day_low_pts=24.25 | after60_move_pts=5.75 | target_hit_after_exit=
- date=2026-10-30 | entry_et=09:39 | side=short | level= | kind= | entry=7662.25 | stop=7678.25 | target=7598.25 | risk_ticks=64.0 | target_ticks=256.0 | exit=target | exit_et=13:50 | mins_in_trade=251.6 | qty=1 | pnl=318.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=30.0 | mfe_ticks=257.0 | heat_before_1R_ticks=30.0 | clean_entry=False | max_fav_by_close_ticks=416.0 | close_vs_entry_ticks=190.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=256.0 | better_entry_30m_ticks=30.0 | best_exit_before_stop_ticks=416.0 | best_exit_et=14:52 | exit_capture_pct=62 | next_level= | next_level_ticks= | trade=2026-10-30 09:39 short | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:39 | wait_mins=4.1 | C=0.77 | swing=7664.0 | S=16.0 | str_h1=0.6 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.87 | str_k1=1.0 | str_k2=-0.97 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7598.25 | risk_usd=80.0 | target_r=4.0 | r_result=3.98 | mfe_r=4.02 | mae_r=0.47 | giveback_r=0.02 | day_open_to_entry_pts=7.25 | pre60_move_pts=18.0 | dist_from_day_high_pts=7.75 | dist_from_day_low_pts=12.5 | after60_move_pts=38.25 | target_hit_after_exit=

### worst 5 trades
- date=2026-02-10 | entry_et=10:00 | side=long | level= | kind= | entry=6997.5 | stop=6970.0 | target=7107.5 | risk_ticks=110.0 | target_ticks=440.0 | exit=stop | exit_et=13:52 | mins_in_trade=232.0 | qty=1 | pnl=-140.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=110.0 | mfe_ticks=36.0 | heat_before_1R_ticks=140.0 | clean_entry=False | max_fav_by_close_ticks=36.0 | close_vs_entry_ticks=-134.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-111.0 | better_entry_30m_ticks=41.0 | best_exit_before_stop_ticks=36.0 | best_exit_et=10:31 | exit_capture_pct=-308 | next_level=4H 02-09 14:00 high | next_level_ticks=12.0 | trade=2026-02-10 10:00 long | trigger_et=10:00 | limit_placed_et=10:00 | fill_et=10:00 | wait_mins=0.0 | C=0.85 | swing=6996.5 | S=27.5 | str_h1=-0.2 | str_h2=0.25 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.41 | str_k1=1.0 | str_k2=-0.75 | str_k3=-0.46 | tp_level= | tp_index= | exit_price=6969.75 | risk_usd=137.5 | target_r=4.0 | r_result=-1.02 | mfe_r=0.33 | mae_r=1.0 | giveback_r=1.34 | day_open_to_entry_pts=7.75 | pre60_move_pts=13.0 | dist_from_day_high_pts=4.75 | dist_from_day_low_pts=22.5 | after60_move_pts=12.5 | target_hit_after_exit=False
- date=2026-10-15 | entry_et=10:00 | side=short | level= | kind= | entry=7728.5 | stop=7756.0 | target=7618.5 | risk_ticks=110.0 | target_ticks=440.0 | exit=stop | exit_et=10:38 | mins_in_trade=38.8 | qty=1 | pnl=-140.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=112.0 | mfe_ticks=4.0 | heat_before_1R_ticks=293.0 | clean_entry=False | max_fav_by_close_ticks=4.0 | close_vs_entry_ticks=-259.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-111.0 | better_entry_30m_ticks=99.0 | best_exit_before_stop_ticks=4.0 | best_exit_et=10:00 | exit_capture_pct=-2775 | next_level=4H 10-15 06:00 low | next_level_ticks=45.0 | trade=2026-10-15 10:00 short | trigger_et=09:55 | limit_placed_et=09:55 | fill_et=10:00 | wait_mins=5.1 | C=0.83 | swing=7728.75 | S=27.5 | str_h1=0.2 | str_h2=0.74 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.31 | str_k1=1.0 | str_k2=-0.99 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7756.25 | risk_usd=137.5 | target_r=4.0 | r_result=-1.02 | mfe_r=0.04 | mae_r=1.02 | giveback_r=1.05 | day_open_to_entry_pts=7.25 | pre60_move_pts=26.25 | dist_from_day_high_pts=19.25 | dist_from_day_low_pts=11.25 | after60_move_pts=3.25 | target_hit_after_exit=False
- date=2026-03-13 | entry_et=09:50 | side=long | level= | kind= | entry=6724.5 | stop=6697.25 | target=6833.5 | risk_ticks=109.0 | target_ticks=436.0 | exit=stop | exit_et=10:17 | mins_in_trade=27.3 | qty=1 | pnl=-139.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=109.0 | mfe_ticks=33.0 | heat_before_1R_ticks=390.0 | clean_entry=False | max_fav_by_close_ticks=33.0 | close_vs_entry_ticks=-362.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-110.0 | better_entry_30m_ticks=133.0 | best_exit_before_stop_ticks=33.0 | best_exit_et=09:54 | exit_capture_pct=-333 | next_level=4H 03-12 10:00 high | next_level_ticks=19.0 | trade=2026-03-13 09:50 long | trigger_et=09:45 | limit_placed_et=09:45 | fill_et=09:50 | wait_mins=5.0 | C=0.65 | swing=6725.25 | S=27.25 | str_h1=-0.6 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.39 | str_k1=1.0 | str_k2=-0.99 | str_k3=-0.15 | tp_level= | tp_index= | exit_price=6697.0 | risk_usd=136.25 | target_r=4.0 | r_result=-1.02 | mfe_r=0.3 | mae_r=1.0 | giveback_r=1.31 | day_open_to_entry_pts=18.0 | pre60_move_pts=10.75 | dist_from_day_high_pts=13.0 | dist_from_day_low_pts=21.25 | after60_move_pts=19.5 | target_hit_after_exit=False
- date=2026-04-16 | entry_et=10:06 | side=short | level= | kind= | entry=7058.0 | stop=7071.25 | target=7013.75 | risk_ticks=53.0 | target_ticks=177.0 | exit=stop | exit_et=11:09 | mins_in_trade=62.6 | qty=2 | pnl=-138.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=53.0 | mfe_ticks=41.0 | heat_before_1R_ticks=124.0 | clean_entry=False | max_fav_by_close_ticks=41.0 | close_vs_entry_ticks=-80.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-54.0 | better_entry_30m_ticks=18.0 | best_exit_before_stop_ticks=41.0 | best_exit_et=10:23 | exit_capture_pct=-132 | next_level=4H 04-15 18:00 low | next_level_ticks=10.0 | trade=2026-04-16 10:06 short | trigger_et=09:55 | limit_placed_et=09:55 | fill_et=10:06 | wait_mins=11.7 | C=0.89 | swing=7059.0 | S=13.25 | str_h1=-0.6 | str_h2=-0.38 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.58 | str_k1=1.0 | str_k2=-0.98 | str_k3=-0.36 | tp_level=7013.75 | tp_index=1.0 | exit_price=7071.5 | risk_usd=132.5 | target_r=3.34 | r_result=-1.04 | mfe_r=0.77 | mae_r=1.0 | giveback_r=1.79 | day_open_to_entry_pts=13.5 | pre60_move_pts=21.0 | dist_from_day_high_pts=16.0 | dist_from_day_low_pts=11.5 | after60_move_pts=4.0 | target_hit_after_exit=False
- date=2026-09-22 | entry_et=09:40 | side=long | level= | kind= | entry=7841.5 | stop=7833.5 | target=7873.5 | risk_ticks=32.0 | target_ticks=128.0 | exit=stop | exit_et=09:56 | mins_in_trade=16.2 | qty=3 | pnl=-128.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=32.0 | mfe_ticks=16.0 | heat_before_1R_ticks=77.0 | clean_entry=False | max_fav_by_close_ticks=21.0 | close_vs_entry_ticks=-5.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-33.0 | better_entry_30m_ticks=33.0 | best_exit_before_stop_ticks=16.0 | best_exit_et=09:41 | exit_capture_pct=-206 | next_level=4H 09-22 02:00 high | next_level_ticks=6.0 | trade=2026-09-22 09:40 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:40 | wait_mins=5.6 | C=1.0 | swing=7842.75 | S=8.0 | str_h1=-0.2 | str_h2=0.08 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=1.0 | str_k1=1.0 | str_k2=-0.88 | str_k3=-0.4 | tp_level= | tp_index= | exit_price=7833.25 | risk_usd=120.0 | target_r=4.0 | r_result=-1.07 | mfe_r=0.5 | mae_r=1.0 | giveback_r=1.53 | day_open_to_entry_pts=4.5 | pre60_move_pts=5.25 | dist_from_day_high_pts=7.0 | dist_from_day_low_pts=6.0 | after60_move_pts=12.5 | target_hit_after_exit=False

## Discrepancy audit

```
pnl_mismatch                       v5_blend_f1515__own 0
pnl_mismatch                       v5_robust_f1515__own 0
pnl_mismatch                       v5_focus_f1515__own 0
limit_fill_not_at_limit            v5_blend_f1515__own 0
limit_fill_not_at_limit            v5_robust_f1515__own 0
limit_fill_not_at_limit            v5_focus_f1515__own 0
stop_slippage_exceeded             v5_blend_f1515__own 0
stop_slippage_exceeded             v5_robust_f1515__own 0
stop_slippage_exceeded             v5_focus_f1515__own 0
loss_over_cap                      v5_blend_f1515__own 0
loss_over_cap                      v5_robust_f1515__own 0
loss_over_cap                      v5_focus_f1515__own 0
target_closer_than_min_r           v5_blend_f1515__own 0
target_closer_than_min_r           v5_robust_f1515__own 0
target_closer_than_min_r           v5_focus_f1515__own 0
trigger_outside_killzone           v5_blend_f1515__own 0
trigger_outside_killzone           v5_robust_f1515__own 0
trigger_outside_killzone           v5_focus_f1515__own 0
fill_outside_killzone              v5_blend_f1515__own 2
fill_outside_killzone              v5_robust_f1515__own 2
fill_outside_killzone              v5_focus_f1515__own 2
entry_at_or_after_flatten          v5_blend_f1515__own 0
entry_at_or_after_flatten          v5_robust_f1515__own 0
entry_at_or_after_flatten          v5_focus_f1515__own 0
flatten_exit_off_time              v5_blend_f1515__own 0
flatten_exit_off_time              v5_robust_f1515__own 0
flatten_exit_off_time              v5_focus_f1515__own 0
over_max_trades_per_day            v5_blend_f1515__own 0
over_max_trades_per_day            v5_robust_f1515__own 0
over_max_trades_per_day            v5_focus_f1515__own 0
after_daily_loss_limit             v5_blend_f1515__own 0
after_daily_loss_limit             v5_robust_f1515__own 0
after_daily_loss_limit             v5_focus_f1515__own 0
c_gate_violated                    v5_blend_f1515__own 0
c_gate_violated                    v5_robust_f1515__own 0
c_gate_violated                    v5_focus_f1515__own 0
entry_without_exit                 v5_blend_f1515__own 0
entry_without_exit                 v5_robust_f1515__own 0
entry_without_exit                 v5_focus_f1515__own 0
exit_without_entry                 v5_blend_f1515__own 0
exit_without_entry                 v5_robust_f1515__own 0
exit_without_entry                 v5_focus_f1515__own 0
overlapping_positions              v5_blend_f1515__own 0
overlapping_positions              v5_robust_f1515__own 0
overlapping_positions              v5_focus_f1515__own 0
qty_not_risk_sized                 v5_blend_f1515__own 0
qty_not_risk_sized                 v5_robust_f1515__own 0
qty_not_risk_sized                 v5_focus_f1515__own 0
signal_side_mismatch               v5_blend_f1515__own 0
signal_side_mismatch               v5_robust_f1515__own 0
signal_side_mismatch               v5_focus_f1515__own 0
cross_model_plan_differs           all              0
```
