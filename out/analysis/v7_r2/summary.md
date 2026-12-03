# Trade analysis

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

## v7_zone__own

118 trades, net $-1,734, win 25%, PF 0.84, avg R -0.12

### by exit
```
          n  win%     net$   avg$  avgR    PF
exit                                         
flatten  15    73   1533.0  102.2  0.91  7.19
stop     85     1 -10282.0 -121.0 -1.05  0.01
target   18   100   7015.0  389.7  3.45   inf
```

### by hour
```
       n  win%   net$   avg$  avgR    PF
hour                                    
09    40    20 -930.0  -23.2 -0.14  0.77
10    48    23 -593.0  -12.4 -0.12  0.87
11     2    50  276.0  138.1  1.33  3.19
13     6    33  254.0   42.3  0.28  1.49
14    16    31 -565.0  -35.3 -0.32  0.54
15     6    50 -176.0  -29.3 -0.25  0.39
```

### by side
```
        n  win%    net$  avg$  avgR    PF
side                                     
long   53    26  -385.0  -7.3 -0.06  0.92
short  65    25 -1350.0 -20.8 -0.17  0.78
```

### by C_tercile
```
            n  win%    net$  avg$  avgR    PF
C_tercile                                    
low        40    18 -1852.0 -46.3 -0.39  0.55
mid        39    31    24.0   0.6  0.00  1.01
high       39    28    93.0   2.4  0.04  1.03
```

### by with_day_move
```
                 n  win%    net$  avg$  avgR    PF
with_day_move                                     
False            7    57   472.0  67.5  0.55  2.27
True           111    23 -2207.0 -19.9 -0.16  0.79
```

### by wait_bin
```
           n  win%   net$   avg$  avgR    PF
wait_bin                                    
<=2m      40    22 -569.0  -14.2 -0.11  0.84
2-5m      24    17 -709.0  -29.5 -0.26  0.71
5-10m     28    25 -719.0  -25.7 -0.23  0.73
10-20m    24    33 -435.0  -18.1 -0.14  0.78
20-30m     2   100  698.0  348.8  3.36   inf
```

### by weekday
```
            n  win%    net$  avg$  avgR    PF
weekday                                      
Friday     19    16  -679.0 -35.7 -0.34  0.65
Monday     20    30    80.0   4.0  0.13  1.05
Thursday   21    43  1064.0  50.6  0.49  1.73
Tuesday    33    24 -1168.0 -35.4 -0.32  0.61
Wednesday  25    16 -1030.0 -41.2 -0.39  0.61
```

### lead-up medians, winners (30) vs losers (88)
```
                        winners  losers
day_open_to_entry_pts      7.88   11.38
pre60_move_pts            14.38   14.25
dist_from_day_high_pts    16.62   13.00
dist_from_day_low_pts     16.25   11.38
wait_mins                  7.40    4.20
C                          0.40    0.39
risk_usd                 116.88  115.00
target_r                   4.00    4.00
heat_before_1R_ticks      11.50   44.50
```

### best 5 trades
- date=2026-10-15 | entry_et=10:46 | side=long | level= | kind= | entry=7759.75 | stop=7753.0 | target=7806.5 | risk_ticks=27.0 | target_ticks=187.0 | exit=flatten | exit_et=15:15 | mins_in_trade=268.8 | qty=3 | pnl=543.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=12.0 | mfe_ticks=149.0 | heat_before_1R_ticks=12.0 | clean_entry=False | max_fav_by_close_ticks=168.0 | close_vs_entry_ticks=134.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=146.0 | better_entry_30m_ticks=12.0 | best_exit_before_stop_ticks=168.0 | best_exit_et=15:22 | exit_capture_pct=87.0 | next_level=4H 10-14 18:00 high | next_level_ticks=39.0 | trade=2026-10-15 10:46 long | trigger_et=10:45 | limit_placed_et=10:45 | fill_et=10:46 | wait_mins=1.2 | C=0.3 | swing=7755.5 | S=6.75 | str_h1=-0.2 | str_h2=-0.74 | str_h3=0.33 | str_l1=0.5 | str_l2=1.0 | str_l3=0.2 | str_k1=1.0 | str_k2=-0.73 | str_k3=-0.13 | tp_level=7806.5 | tp_index=0.0 | exit_price=7796.25 | risk_usd=101.25 | target_r=6.93 | r_result=5.36 | mfe_r=5.52 | mae_r=0.44 | giveback_r=0.11 | day_open_to_entry_pts=24.0 | pre60_move_pts=25.25 | dist_from_day_high_pts=6.25 | dist_from_day_low_pts=42.5 | after60_move_pts=5.5 | target_hit_after_exit=
- date=2026-01-14 | entry_et=09:49 | side=short | level= | kind= | entry=6964.0 | stop=6972.75 | target=6929.0 | risk_ticks=35.0 | target_ticks=140.0 | exit=target | exit_et=10:49 | mins_in_trade=60.2 | qty=3 | pnl=500.5 | partial_qty=2 | partial_pnl=327.0 | mae_ticks=29.0 | mfe_ticks=141.0 | heat_before_1R_ticks=11.0 | clean_entry=False | max_fav_by_close_ticks=163.0 | close_vs_entry_ticks=16.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=134.67 | better_entry_30m_ticks=29.0 | best_exit_before_stop_ticks=163.0 | best_exit_et=11:55 | exit_capture_pct=83.0 | next_level= | next_level_ticks= | trade=2026-01-14 09:49 short | trigger_et=09:45 | limit_placed_et=09:45 | fill_et=09:49 | wait_mins=4.0 | C=0.41 | swing=6967.0 | S=8.75 | str_h1=0.2 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.01 | str_k1=1.0 | str_k2=-0.95 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=6929.0 | risk_usd=131.25 | target_r=4.0 | r_result=3.81 | mfe_r=4.03 | mae_r=0.83 | giveback_r=0.18 | day_open_to_entry_pts=8.25 | pre60_move_pts=12.5 | dist_from_day_high_pts=15.75 | dist_from_day_low_pts=11.5 | after60_move_pts=2.5 | target_hit_after_exit=
- date=2026-10-30 | entry_et=09:39 | side=short | level= | kind= | entry=7662.25 | stop=7670.5 | target=7629.25 | risk_ticks=33.0 | target_ticks=132.0 | exit=target | exit_et=10:23 | mins_in_trade=44.5 | qty=3 | pnl=473.0 | partial_qty=2 | partial_pnl=309.5 | mae_ticks=30.0 | mfe_ticks=133.0 | heat_before_1R_ticks=11.0 | clean_entry=False | max_fav_by_close_ticks=416.0 | close_vs_entry_ticks=190.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=127.33 | better_entry_30m_ticks=30.0 | best_exit_before_stop_ticks=416.0 | best_exit_et=14:52 | exit_capture_pct=31.0 | next_level= | next_level_ticks= | trade=2026-10-30 09:39 short | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:39 | wait_mins=4.1 | C=0.56 | swing=7664.0 | S=8.25 | str_h1=0.6 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.87 | str_k1=1.0 | str_k2=-0.97 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7629.25 | risk_usd=123.75 | target_r=4.0 | r_result=3.82 | mfe_r=4.03 | mae_r=0.91 | giveback_r=0.17 | day_open_to_entry_pts=7.25 | pre60_move_pts=18.0 | dist_from_day_high_pts=7.75 | dist_from_day_low_pts=12.5 | after60_move_pts=1.0 | target_hit_after_exit=
- date=2026-07-23 | entry_et=10:57 | side=short | level= | kind= | entry=7445.5 | stop=7451.5 | target=7421.5 | risk_ticks=24.0 | target_ticks=96.0 | exit=target | exit_et=11:22 | mins_in_trade=25.6 | qty=4 | pnl=461.5 | partial_qty=2 | partial_pnl=224.5 | mae_ticks=2.0 | mfe_ticks=97.0 | heat_before_1R_ticks=2.0 | clean_entry=True | max_fav_by_close_ticks=135.0 | close_vs_entry_ticks=66.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=93.5 | better_entry_30m_ticks=2.0 | best_exit_before_stop_ticks=135.0 | best_exit_et=11:31 | exit_capture_pct=69.0 | next_level= | next_level_ticks= | trade=2026-07-23 10:57 short | trigger_et=10:55 | limit_placed_et=10:55 | fill_et=10:57 | wait_mins=2.3 | C=0.37 | swing=7445.0 | S=6.0 | str_h1=-0.2 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=-0.04 | str_k1=1.0 | str_k2=-0.97 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7421.5 | risk_usd=120.0 | target_r=4.0 | r_result=3.85 | mfe_r=4.04 | mae_r=0.08 | giveback_r=0.15 | day_open_to_entry_pts=8.0 | pre60_move_pts=25.75 | dist_from_day_high_pts=40.75 | dist_from_day_low_pts=5.5 | after60_move_pts=9.75 | target_hit_after_exit=
- date=2026-05-18 | entry_et=10:42 | side=short | level= | kind= | entry=7425.0 | stop=7439.0 | target=7378.0 | risk_ticks=56.0 | target_ticks=188.0 | exit=target | exit_et=14:27 | mins_in_trade=224.3 | qty=2 | pnl=454.5 | partial_qty=1 | partial_pnl=221.0 | mae_ticks=22.0 | mfe_ticks=189.0 | heat_before_1R_ticks=22.0 | clean_entry=False | max_fav_by_close_ticks=206.0 | close_vs_entry_ticks=-0.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=183.0 | better_entry_30m_ticks=22.0 | best_exit_before_stop_ticks=206.0 | best_exit_et=14:58 | exit_capture_pct=89.0 | next_level=4H 05-15 06:00 low | next_level_ticks=19.0 | trade=2026-05-18 10:42 short | trigger_et=10:35 | limit_placed_et=10:35 | fill_et=10:42 | wait_mins=8.0 | C=0.39 | swing=7415.25 | S=14.0 | str_h1=0.2 | str_h2=-0.22 | str_h3=-0.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.47 | str_k1=1.0 | str_k2=-0.01 | str_k3=-0.4 | tp_level=7378.0 | tp_index=0.0 | exit_price=7378.0 | risk_usd=140.0 | target_r=3.36 | r_result=3.25 | mfe_r=3.38 | mae_r=0.39 | giveback_r=0.11 | day_open_to_entry_pts=13.5 | pre60_move_pts=13.75 | dist_from_day_high_pts=29.25 | dist_from_day_low_pts=20.75 | after60_move_pts=4.5 | target_hit_after_exit=

### worst 5 trades
- date=2026-01-20 | entry_et=09:45 | side=long | level= | kind= | entry=6881.5 | stop=6872.5 | target=6909.75 | risk_ticks=36.0 | target_ticks=113.0 | exit=stop | exit_et=10:01 | mins_in_trade=16.4 | qty=3 | pnl=-143.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=36.0 | mfe_ticks=35.0 | heat_before_1R_ticks=63.0 | clean_entry=False | max_fav_by_close_ticks=93.0 | close_vs_entry_ticks=-226.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-37.0 | better_entry_30m_ticks=63.0 | best_exit_before_stop_ticks=35.0 | best_exit_et=09:52 | exit_capture_pct=-106.0 | next_level=4H 01-19 06:00 low | next_level_ticks=24.0 | trade=2026-01-20 09:45 long | trigger_et=09:45 | limit_placed_et=09:45 | fill_et=09:45 | wait_mins=0.4 | C=0.31 | swing=6887.25 | S=9.0 | str_h1=0.0 | str_h2=-1.0 | str_h3=0.11 | str_l1=0.5 | str_l2=1.0 | str_l3=0.44 | str_k1=1.0 | str_k2=-0.21 | str_k3=-0.46 | tp_level=6909.75 | tp_index=0.0 | exit_price=6872.25 | risk_usd=135.0 | target_r=3.14 | r_result=-1.06 | mfe_r=0.97 | mae_r=1.0 | giveback_r=2.0 | day_open_to_entry_pts=9.75 | pre60_move_pts=18.5 | dist_from_day_high_pts=8.25 | dist_from_day_low_pts=10.5 | after60_move_pts=32.5 | target_hit_after_exit=False
- date=2026-07-01 | entry_et=09:46 | side=short | level= | kind= | entry=7520.75 | stop=7534.5 | target=7465.75 | risk_ticks=55.0 | target_ticks=220.0 | exit=stop | exit_et=09:58 | mins_in_trade=12.7 | qty=2 | pnl=-143.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=55.0 | mfe_ticks=13.0 | heat_before_1R_ticks=233.0 | clean_entry=False | max_fav_by_close_ticks=13.0 | close_vs_entry_ticks=-104.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-56.0 | better_entry_30m_ticks=126.0 | best_exit_before_stop_ticks=13.0 | best_exit_et=09:47 | exit_capture_pct=-431.0 | next_level=4H 06-30 22:00 low | next_level_ticks=13.0 | trade=2026-07-01 09:46 short | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:46 | wait_mins=11.1 | C=0.44 | swing=7510.5 | S=13.75 | str_h1=0.2 | str_h2=0.35 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.34 | str_k1=1.0 | str_k2=-0.94 | str_k3=-0.36 | tp_level= | tp_index= | exit_price=7534.75 | risk_usd=137.5 | target_r=4.0 | r_result=-1.04 | mfe_r=0.24 | mae_r=1.0 | giveback_r=1.25 | day_open_to_entry_pts=11.5 | pre60_move_pts=21.0 | dist_from_day_high_pts=13.25 | dist_from_day_low_pts=15.0 | after60_move_pts=2.75 | target_hit_after_exit=False
- date=2026-11-18 | entry_et=09:58 | side=short | level= | kind= | entry=7363.5 | stop=7377.25 | target=7316.75 | risk_ticks=55.0 | target_ticks=187.0 | exit=stop | exit_et=10:00 | mins_in_trade=2.0 | qty=2 | pnl=-143.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=56.0 | mfe_ticks=5.0 | heat_before_1R_ticks=97.0 | clean_entry=False | max_fav_by_close_ticks=233.0 | close_vs_entry_ticks=59.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=True | with_day_move=True | exit_ticks=-56.0 | better_entry_30m_ticks=97.0 | best_exit_before_stop_ticks=5.0 | best_exit_et=09:58 | exit_capture_pct=-1120.0 | next_level=4H 11-17 14:00 low | next_level_ticks=187.0 | trade=2026-11-18 09:58 short | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:58 | wait_mins=18.1 | C=0.39 | swing=7362.25 | S=13.75 | str_h1=-0.2 | str_h2=-0.12 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.07 | str_k1=1.0 | str_k2=-0.79 | str_k3=0.68 | tp_level=7316.75 | tp_index=0.0 | exit_price=7377.5 | risk_usd=137.5 | target_r=3.4 | r_result=-1.04 | mfe_r=0.09 | mae_r=1.02 | giveback_r=1.11 | day_open_to_entry_pts=8.0 | pre60_move_pts=29.0 | dist_from_day_high_pts=25.25 | dist_from_day_low_pts=40.25 | after60_move_pts=56.5 | target_hit_after_exit=True
- date=2025-12-11 | entry_et=10:35 | side=long | level= | kind= | entry=6876.0 | stop=6869.5 | target=6908.0 | risk_ticks=26.0 | target_ticks=128.0 | exit=stop | exit_et=10:48 | mins_in_trade=13.0 | qty=4 | pnl=-141.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=29.0 | mfe_ticks=14.0 | heat_before_1R_ticks=75.0 | clean_entry=False | max_fav_by_close_ticks=133.0 | close_vs_entry_ticks=108.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=True | with_day_move=True | exit_ticks=-27.0 | better_entry_30m_ticks=75.0 | best_exit_before_stop_ticks=14.0 | best_exit_et=10:39 | exit_capture_pct=-193.0 | next_level=4H 12-11 06:00 high | next_level_ticks=4.0 | trade=2025-12-11 10:35 long | trigger_et=10:25 | limit_placed_et=10:25 | fill_et=10:35 | wait_mins=10.0 | C=0.35 | swing=6875.25 | S=6.5 | str_h1=0.0 | str_h2=-0.62 | str_h3=0.37 | str_l1=0.5 | str_l2=1.0 | str_l3=0.34 | str_k1=1.0 | str_k2=-0.74 | str_k3=-0.09 | tp_level=6908.0 | tp_index=0.0 | exit_price=6869.25 | risk_usd=130.0 | target_r=4.92 | r_result=-1.08 | mfe_r=0.54 | mae_r=1.12 | giveback_r=1.58 | day_open_to_entry_pts=8.0 | pre60_move_pts=11.0 | dist_from_day_high_pts=8.75 | dist_from_day_low_pts=38.0 | after60_move_pts=17.25 | target_hit_after_exit=True
- date=2026-01-28 | entry_et=14:30 | side=short | level= | kind= | entry=6999.5 | stop=7006.0 | target=6972.0 | risk_ticks=26.0 | target_ticks=110.0 | exit=stop | exit_et=14:30 | mins_in_trade=0.3 | qty=4 | pnl=-141.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=26.0 | mfe_ticks=4.0 | heat_before_1R_ticks=62.0 | clean_entry=False | max_fav_by_close_ticks=24.0 | close_vs_entry_ticks=-41.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-27.0 | better_entry_30m_ticks=53.0 | best_exit_before_stop_ticks=4.0 | best_exit_et=14:30 | exit_capture_pct=-675.0 | next_level=4H 01-27 10:00 low | next_level_ticks=6.0 | trade=2026-01-28 14:30 short | trigger_et=14:30 | limit_placed_et=14:30 | fill_et=14:30 | wait_mins=0.7 | C=0.35 | swing=6997.0 | S=6.5 | str_h1=0.2 | str_h2=-0.93 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.38 | str_k1=1.0 | str_k2=-0.95 | str_k3=-0.29 | tp_level=6972.0 | tp_index=0.0 | exit_price=7006.25 | risk_usd=130.0 | target_r=4.23 | r_result=-1.08 | mfe_r=0.15 | mae_r=1.0 | giveback_r=1.19 | day_open_to_entry_pts=23.25 | pre60_move_pts=10.25 | dist_from_day_high_pts=31.5 | dist_from_day_low_pts=7.25 | after60_move_pts=12.75 | target_hit_after_exit=False

## v7_zone_run8__own

119 trades, net $-542, win 36%, PF 0.94, avg R -0.02

### by exit
```
           n  win%    net$   avg$  avgR     PF
exit                                          
flatten   15    80  2128.0  141.8  1.23  12.17
stop     100    27 -6050.0  -60.5 -0.52   0.33
target     4   100  3380.0  845.1  7.68    inf
```

### by hour
```
       n  win%    net$   avg$  avgR    PF
hour                                     
09    40    35  -242.0   -6.1  0.02  0.92
10    49    35 -1646.0  -33.6 -0.30  0.58
11     2    50   690.0  345.0  3.28  6.47
13     6    33   818.0  136.2  1.02  2.58
14    16    38    16.0    1.0  0.00  1.01
15     6    50  -176.0  -29.3 -0.25  0.39
```

### by side
```
        n  win%    net$  avg$  avgR    PF
side                                     
long   54    37  1017.0  18.8  0.18  1.25
short  65    35 -1559.0 -24.0 -0.19  0.70
```

### by C_tercile
```
            n  win%   net$  avg$  avgR    PF
C_tercile                                   
low        40    35 -513.0 -12.8 -0.09  0.84
mid        39    36 -420.0 -10.8 -0.06  0.87
high       40    38  391.0   9.8  0.08  1.13
```

### by with_day_move
```
                 n  win%    net$  avg$  avgR    PF
with_day_move                                     
False            9    67   759.0  84.4  0.74  3.03
True           110    34 -1301.0 -11.8 -0.08  0.85
```

### by wait_bin
```
           n  win%    net$   avg$  avgR    PF
wait_bin                                     
<=2m      39    36  -847.0  -21.7 -0.16  0.71
2-5m      24    29 -1292.0  -53.9 -0.49  0.36
5-10m     28    32   456.0   16.3  0.15  1.20
10-20m    24    38   -95.0   -4.0 -0.01  0.95
20-30m     4   100  1237.0  309.2  2.79   inf
```

### by weekday
```
            n  win%    net$  avg$  avgR    PF
weekday                                      
Friday     19    21  -982.0 -51.7 -0.47  0.42
Monday     21    38   683.0  32.5  0.39  1.44
Thursday   22    50   232.0  10.6  0.10  1.17
Tuesday    32    28 -1520.0 -47.5 -0.41  0.45
Wednesday  25    44  1044.0  41.8  0.36  1.58
```

### lead-up medians, winners (43) vs losers (76)
```
                        winners  losers
day_open_to_entry_pts      8.50    9.88
pre60_move_pts            15.00   14.25
dist_from_day_high_pts    16.25   12.75
dist_from_day_low_pts     16.25   11.50
wait_mins                  6.90    4.75
C                          0.39    0.40
risk_usd                 112.50  118.75
target_r                   8.00    8.00
heat_before_1R_ticks      13.00   55.00
```

### best 5 trades
- date=2026-01-21 | entry_et=13:57 | side=long | level= | kind= | entry=6861.5 | stop=6853.0 | target=6929.5 | risk_ticks=34.0 | target_ticks=272.0 | exit=target | exit_et=14:42 | mins_in_trade=45.4 | qty=3 | pnl=980.5 | partial_qty=2 | partial_pnl=642.0 | mae_ticks=25.0 | mfe_ticks=273.0 | heat_before_1R_ticks=25.0 | clean_entry=False | max_fav_by_close_ticks=335.0 | close_vs_entry_ticks=196.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=262.67 | better_entry_30m_ticks=25.0 | best_exit_before_stop_ticks=335.0 | best_exit_et=15:00 | exit_capture_pct=78.0 | next_level=4H 01-19 22:00 low | next_level_ticks=69.0 | trade=2026-01-21 13:57 long | trigger_et=13:50 | limit_placed_et=13:50 | fill_et=13:57 | wait_mins=7.3 | C=0.51 | swing=6866.25 | S=8.5 | str_h1=-0.2 | str_h2=0.46 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.46 | str_k1=1.0 | str_k2=-0.13 | str_k3=-0.13 | tp_level= | tp_index= | exit_price=6929.5 | risk_usd=127.5 | target_r=8.0 | r_result=7.69 | mfe_r=8.03 | mae_r=0.74 | giveback_r=0.3 | day_open_to_entry_pts=8.75 | pre60_move_pts=17.75 | dist_from_day_high_pts=47.25 | dist_from_day_low_pts=24.25 | after60_move_pts=15.75 | target_hit_after_exit=
- date=2026-11-11 | entry_et=11:08 | side=long | level= | kind= | entry=7624.0 | stop=7619.75 | target=7658.0 | risk_ticks=17.0 | target_ticks=136.0 | exit=target | exit_et=12:40 | mins_in_trade=91.5 | qty=5 | pnl=816.25 | partial_qty=3 | partial_pnl=479.25 | mae_ticks=10.0 | mfe_ticks=138.0 | heat_before_1R_ticks=10.0 | clean_entry=False | max_fav_by_close_ticks=190.0 | close_vs_entry_ticks=61.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=131.8 | better_entry_30m_ticks=10.0 | best_exit_before_stop_ticks=190.0 | best_exit_et=13:45 | exit_capture_pct=69.0 | next_level= | next_level_ticks= | trade=2026-11-11 11:08 long | trigger_et=10:55 | limit_placed_et=10:55 | fill_et=11:08 | wait_mins=13.7 | C=0.42 | swing=7624.75 | S=4.25 | str_h1=-0.2 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.34 | str_k1=1.0 | str_k2=-0.94 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7658.0 | risk_usd=106.25 | target_r=8.0 | r_result=7.68 | mfe_r=8.12 | mae_r=0.59 | giveback_r=0.36 | day_open_to_entry_pts=11.5 | pre60_move_pts=15.25 | dist_from_day_high_pts=9.0 | dist_from_day_low_pts=30.75 | after60_move_pts=11.0 | target_hit_after_exit=
- date=2026-10-05 | entry_et=09:44 | side=long | level= | kind= | entry=7784.75 | stop=7777.75 | target=7840.75 | risk_ticks=28.0 | target_ticks=224.0 | exit=target | exit_et=15:02 | mins_in_trade=317.8 | qty=3 | pnl=805.5 | partial_qty=2 | partial_pnl=527.0 | mae_ticks=15.0 | mfe_ticks=225.0 | heat_before_1R_ticks=15.0 | clean_entry=False | max_fav_by_close_ticks=251.0 | close_vs_entry_ticks=159.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=216.0 | better_entry_30m_ticks=15.0 | best_exit_before_stop_ticks=251.0 | best_exit_et=15:19 | exit_capture_pct=86.0 | next_level=4H 10-04 22:00 high | next_level_ticks=15.0 | trade=2026-10-05 09:44 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:44 | wait_mins=9.5 | C=0.39 | swing=7780.5 | S=7.0 | str_h1=0.0 | str_h2=-0.02 | str_h3=0.39 | str_l1=0.5 | str_l2=1.0 | str_l3=0.36 | str_k1=1.0 | str_k2=-0.77 | str_k3=-0.34 | tp_level= | tp_index= | exit_price=7840.75 | risk_usd=105.0 | target_r=8.0 | r_result=7.67 | mfe_r=8.04 | mae_r=0.54 | giveback_r=0.32 | day_open_to_entry_pts=6.25 | pre60_move_pts=13.5 | dist_from_day_high_pts=6.5 | dist_from_day_low_pts=6.5 | after60_move_pts=6.75 | target_hit_after_exit=
- date=2026-08-03 | entry_et=09:40 | side=long | level= | kind= | entry=7565.0 | stop=7558.25 | target=7619.0 | risk_ticks=27.0 | target_ticks=216.0 | exit=target | exit_et=13:19 | mins_in_trade=218.9 | qty=3 | pnl=778.0 | partial_qty=2 | partial_pnl=509.5 | mae_ticks=16.0 | mfe_ticks=217.0 | heat_before_1R_ticks=16.0 | clean_entry=False | max_fav_by_close_ticks=291.0 | close_vs_entry_ticks=256.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=208.67 | better_entry_30m_ticks=16.0 | best_exit_before_stop_ticks=291.0 | best_exit_et=15:02 | exit_capture_pct=72.0 | next_level=4H 08-03 02:00 high | next_level_ticks=4.0 | trade=2026-08-03 09:40 long | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:40 | wait_mins=0.3 | C=0.49 | swing=7566.25 | S=6.75 | str_h1=-0.2 | str_h2=0.46 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.39 | str_k1=1.0 | str_k2=-0.84 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7619.0 | risk_usd=101.25 | target_r=8.0 | r_result=7.68 | mfe_r=8.04 | mae_r=0.59 | giveback_r=0.31 | day_open_to_entry_pts=18.75 | pre60_move_pts=7.0 | dist_from_day_high_pts=6.0 | dist_from_day_low_pts=22.25 | after60_move_pts=16.0 | target_hit_after_exit=
- date=2026-08-11 | entry_et=10:00 | side=short | level= | kind= | entry=7785.5 | stop=7793.0 | target=7725.5 | risk_ticks=30.0 | target_ticks=240.0 | exit=flatten | exit_et=15:15 | mins_in_trade=314.1 | qty=3 | pnl=558.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=6.0 | mfe_ticks=190.0 | heat_before_1R_ticks=6.0 | clean_entry=False | max_fav_by_close_ticks=190.0 | close_vs_entry_ticks=144.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=150.0 | better_entry_30m_ticks=6.0 | best_exit_before_stop_ticks=190.0 | best_exit_et=14:29 | exit_capture_pct=79.0 | next_level=4H 08-11 02:00 high | next_level_ticks=4.0 | trade=2026-08-11 10:00 short | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=10:00 | wait_mins=25.9 | C=0.3 | swing=7785.25 | S=7.5 | str_h1=-0.2 | str_h2=-0.82 | str_h3=0.02 | str_l1=0.5 | str_l2=1.0 | str_l3=0.36 | str_k1=1.0 | str_k2=-0.03 | str_k3=-0.37 | tp_level= | tp_index= | exit_price=7748.0 | risk_usd=112.5 | target_r=8.0 | r_result=4.96 | mfe_r=6.33 | mae_r=0.2 | giveback_r=1.33 | day_open_to_entry_pts=6.25 | pre60_move_pts=8.5 | dist_from_day_high_pts=7.0 | dist_from_day_low_pts=13.75 | after60_move_pts=4.75 | target_hit_after_exit=

### worst 5 trades
- date=2026-01-20 | entry_et=09:45 | side=long | level= | kind= | entry=6881.5 | stop=6872.5 | target=6953.5 | risk_ticks=36.0 | target_ticks=288.0 | exit=stop | exit_et=10:01 | mins_in_trade=16.4 | qty=3 | pnl=-143.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=36.0 | mfe_ticks=35.0 | heat_before_1R_ticks=63.0 | clean_entry=False | max_fav_by_close_ticks=93.0 | close_vs_entry_ticks=-226.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-37.0 | better_entry_30m_ticks=63.0 | best_exit_before_stop_ticks=35.0 | best_exit_et=09:52 | exit_capture_pct=-106.0 | next_level=4H 01-19 06:00 low | next_level_ticks=24.0 | trade=2026-01-20 09:45 long | trigger_et=09:45 | limit_placed_et=09:45 | fill_et=09:45 | wait_mins=0.4 | C=0.31 | swing=6887.25 | S=9.0 | str_h1=0.0 | str_h2=-1.0 | str_h3=0.11 | str_l1=0.5 | str_l2=1.0 | str_l3=0.44 | str_k1=1.0 | str_k2=-0.21 | str_k3=-0.46 | tp_level= | tp_index= | exit_price=6872.25 | risk_usd=135.0 | target_r=8.0 | r_result=-1.06 | mfe_r=0.97 | mae_r=1.0 | giveback_r=2.0 | day_open_to_entry_pts=9.75 | pre60_move_pts=18.5 | dist_from_day_high_pts=8.25 | dist_from_day_low_pts=10.5 | after60_move_pts=32.5 | target_hit_after_exit=False
- date=2026-07-01 | entry_et=09:46 | side=short | level= | kind= | entry=7520.75 | stop=7534.5 | target=7410.75 | risk_ticks=55.0 | target_ticks=440.0 | exit=stop | exit_et=09:58 | mins_in_trade=12.7 | qty=2 | pnl=-143.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=55.0 | mfe_ticks=13.0 | heat_before_1R_ticks=233.0 | clean_entry=False | max_fav_by_close_ticks=13.0 | close_vs_entry_ticks=-104.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-56.0 | better_entry_30m_ticks=126.0 | best_exit_before_stop_ticks=13.0 | best_exit_et=09:47 | exit_capture_pct=-431.0 | next_level=4H 06-30 22:00 low | next_level_ticks=13.0 | trade=2026-07-01 09:46 short | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:46 | wait_mins=11.1 | C=0.44 | swing=7510.5 | S=13.75 | str_h1=0.2 | str_h2=0.35 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.34 | str_k1=1.0 | str_k2=-0.94 | str_k3=-0.36 | tp_level= | tp_index= | exit_price=7534.75 | risk_usd=137.5 | target_r=8.0 | r_result=-1.04 | mfe_r=0.24 | mae_r=1.0 | giveback_r=1.25 | day_open_to_entry_pts=11.5 | pre60_move_pts=21.0 | dist_from_day_high_pts=13.25 | dist_from_day_low_pts=15.0 | after60_move_pts=2.75 | target_hit_after_exit=False
- date=2026-11-18 | entry_et=09:58 | side=short | level= | kind= | entry=7363.5 | stop=7377.25 | target=7253.5 | risk_ticks=55.0 | target_ticks=440.0 | exit=stop | exit_et=10:00 | mins_in_trade=2.0 | qty=2 | pnl=-143.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=56.0 | mfe_ticks=5.0 | heat_before_1R_ticks=97.0 | clean_entry=False | max_fav_by_close_ticks=233.0 | close_vs_entry_ticks=59.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-56.0 | better_entry_30m_ticks=97.0 | best_exit_before_stop_ticks=5.0 | best_exit_et=09:58 | exit_capture_pct=-1120.0 | next_level=4H 11-17 14:00 low | next_level_ticks=187.0 | trade=2026-11-18 09:58 short | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:58 | wait_mins=18.1 | C=0.39 | swing=7362.25 | S=13.75 | str_h1=-0.2 | str_h2=-0.12 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.07 | str_k1=1.0 | str_k2=-0.79 | str_k3=0.68 | tp_level= | tp_index= | exit_price=7377.5 | risk_usd=137.5 | target_r=8.0 | r_result=-1.04 | mfe_r=0.09 | mae_r=1.02 | giveback_r=1.11 | day_open_to_entry_pts=8.0 | pre60_move_pts=29.0 | dist_from_day_high_pts=25.25 | dist_from_day_low_pts=40.25 | after60_move_pts=56.5 | target_hit_after_exit=False
- date=2025-12-11 | entry_et=10:35 | side=long | level= | kind= | entry=6876.0 | stop=6869.5 | target=6928.0 | risk_ticks=26.0 | target_ticks=208.0 | exit=stop | exit_et=10:48 | mins_in_trade=13.0 | qty=4 | pnl=-141.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=29.0 | mfe_ticks=14.0 | heat_before_1R_ticks=75.0 | clean_entry=False | max_fav_by_close_ticks=133.0 | close_vs_entry_ticks=108.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-27.0 | better_entry_30m_ticks=75.0 | best_exit_before_stop_ticks=14.0 | best_exit_et=10:39 | exit_capture_pct=-193.0 | next_level=4H 12-11 06:00 high | next_level_ticks=4.0 | trade=2025-12-11 10:35 long | trigger_et=10:25 | limit_placed_et=10:25 | fill_et=10:35 | wait_mins=10.0 | C=0.35 | swing=6875.25 | S=6.5 | str_h1=0.0 | str_h2=-0.62 | str_h3=0.37 | str_l1=0.5 | str_l2=1.0 | str_l3=0.34 | str_k1=1.0 | str_k2=-0.74 | str_k3=-0.09 | tp_level= | tp_index= | exit_price=6869.25 | risk_usd=130.0 | target_r=8.0 | r_result=-1.08 | mfe_r=0.54 | mae_r=1.12 | giveback_r=1.58 | day_open_to_entry_pts=8.0 | pre60_move_pts=11.0 | dist_from_day_high_pts=8.75 | dist_from_day_low_pts=38.0 | after60_move_pts=17.25 | target_hit_after_exit=False
- date=2026-01-28 | entry_et=14:30 | side=short | level= | kind= | entry=6999.5 | stop=7006.0 | target=6947.5 | risk_ticks=26.0 | target_ticks=208.0 | exit=stop | exit_et=14:30 | mins_in_trade=0.3 | qty=4 | pnl=-141.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=26.0 | mfe_ticks=4.0 | heat_before_1R_ticks=62.0 | clean_entry=False | max_fav_by_close_ticks=24.0 | close_vs_entry_ticks=-41.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-27.0 | better_entry_30m_ticks=53.0 | best_exit_before_stop_ticks=4.0 | best_exit_et=14:30 | exit_capture_pct=-675.0 | next_level=4H 01-27 10:00 low | next_level_ticks=6.0 | trade=2026-01-28 14:30 short | trigger_et=14:30 | limit_placed_et=14:30 | fill_et=14:30 | wait_mins=0.7 | C=0.35 | swing=6997.0 | S=6.5 | str_h1=0.2 | str_h2=-0.93 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.38 | str_k1=1.0 | str_k2=-0.95 | str_k3=-0.29 | tp_level= | tp_index= | exit_price=7006.25 | risk_usd=130.0 | target_r=8.0 | r_result=-1.08 | mfe_r=0.15 | mae_r=1.0 | giveback_r=1.19 | day_open_to_entry_pts=23.25 | pre60_move_pts=10.25 | dist_from_day_high_pts=31.5 | dist_from_day_low_pts=7.25 | after60_move_pts=12.75 | target_hit_after_exit=False

## v7_zone_tp6__own

117 trades, net $961, win 26%, PF 1.09, avg R 0.10

### by exit
```
          n  win%     net$   avg$  avgR     PF
exit                                          
flatten  22    82   3524.0  160.2  1.35  15.24
stop     83     0 -10286.0 -123.9 -1.08   0.00
target   12   100   7723.0  643.6  5.99    inf
```

### by hour
```
       n  win%   net$   avg$  avgR    PF
hour                                    
09    40    20  612.0   15.3  0.24  1.15
10    48    21 -812.0  -16.9 -0.16  0.83
11     2    50  481.0  240.6  2.30  4.81
13     5    40  764.0  152.8  1.15  3.01
14    17    35  -42.0   -2.4 -0.03  0.97
15     5    60  -44.0   -8.7 -0.08  0.72
```

### by side
```
        n  win%   net$  avg$  avgR    PF
side                                    
long   53    26  399.0   7.5  0.07  1.09
short  64    25  562.0   8.8  0.12  1.10
```

### by C_tercile
```
            n  win%    net$  avg$  avgR    PF
C_tercile                                    
low        39    21  -228.0  -5.8 -0.05  0.94
mid        39    28  -220.0  -5.6 -0.01  0.93
high       39    28  1409.0  36.1  0.36  1.42
```

### by with_day_move
```
                 n  win%    net$   avg$  avgR    PF
with_day_move                                      
False            8    62  1338.0  167.2  1.41  4.58
True           109    23  -377.0   -3.5  0.00  0.96
```

### by wait_bin
```
           n  win%    net$   avg$  avgR    PF
wait_bin                                     
<=2m      39    23   786.0   20.2  0.19  1.23
2-5m      24    12 -1221.0  -50.9 -0.40  0.52
5-10m     28    25  -112.0   -4.0 -0.03  0.96
10-20m    23    35  -228.0   -9.9 -0.08  0.88
20-30m     3   100  1736.0  578.8  5.40   inf
```

### by weekday
```
            n  win%    net$  avg$  avgR    PF
weekday                                      
Friday     19    16  -285.0 -15.0 -0.16  0.85
Monday     19    32   448.0  23.6  0.37  1.29
Thursday   22    41  1885.0  85.7  0.83  2.18
Tuesday    32    25  -337.0 -10.5 -0.10  0.88
Wednesday  25    16  -749.0 -30.0 -0.29  0.71
```

### lead-up medians, winners (30) vs losers (87)
```
                        winners  losers
day_open_to_entry_pts      7.50   10.25
pre60_move_pts            14.38   14.50
dist_from_day_high_pts    16.62   13.00
dist_from_day_low_pts     16.25   11.50
wait_mins                  7.75    3.90
C                          0.40    0.39
risk_usd                 113.75  115.00
target_r                   6.00    6.00
heat_before_1R_ticks      12.50   42.00
```

### best 5 trades
- date=2025-12-12 | entry_et=09:52 | side=short | level= | kind= | entry=6892.0 | stop=6896.5 | target=6858.0 | risk_ticks=18.0 | target_ticks=136.0 | exit=target | exit_et=10:28 | mins_in_trade=36.2 | qty=5 | pnl=816.25 | partial_qty=3 | partial_pnl=479.25 | mae_ticks=10.0 | mfe_ticks=137.0 | heat_before_1R_ticks=10.0 | clean_entry=False | max_fav_by_close_ticks=348.0 | close_vs_entry_ticks=258.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=131.8 | better_entry_30m_ticks=10.0 | best_exit_before_stop_ticks=348.0 | best_exit_et=11:38 | exit_capture_pct=38.0 | next_level=4H 12-11 06:00 high | next_level_ticks=60.0 | trade=2025-12-12 09:52 short | trigger_et=09:50 | limit_placed_et=09:50 | fill_et=09:52 | wait_mins=2.0 | C=0.49 | swing=6893.25 | S=4.5 | str_h1=-0.6 | str_h2=0.33 | str_h3=1.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.36 | str_k1=1.0 | str_k2=-0.96 | str_k3=0.18 | tp_level=6858.0 | tp_index=0.0 | exit_price=6858.0 | risk_usd=112.5 | target_r=7.56 | r_result=7.26 | mfe_r=7.61 | mae_r=0.56 | giveback_r=0.29 | day_open_to_entry_pts=4.25 | pre60_move_pts=15.25 | dist_from_day_high_pts=11.0 | dist_from_day_low_pts=6.25 | after60_move_pts=47.75 | target_hit_after_exit=
- date=2026-01-21 | entry_et=13:57 | side=long | level= | kind= | entry=6861.5 | stop=6853.0 | target=6916.5 | risk_ticks=34.0 | target_ticks=220.0 | exit=target | exit_et=14:37 | mins_in_trade=39.8 | qty=3 | pnl=790.5 | partial_qty=2 | partial_pnl=517.0 | mae_ticks=25.0 | mfe_ticks=221.0 | heat_before_1R_ticks=25.0 | clean_entry=False | max_fav_by_close_ticks=335.0 | close_vs_entry_ticks=196.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=212.0 | better_entry_30m_ticks=25.0 | best_exit_before_stop_ticks=335.0 | best_exit_et=15:00 | exit_capture_pct=63.0 | next_level=4H 01-19 22:00 low | next_level_ticks=69.0 | trade=2026-01-21 13:57 long | trigger_et=13:50 | limit_placed_et=13:50 | fill_et=13:57 | wait_mins=7.3 | C=0.51 | swing=6866.25 | S=8.5 | str_h1=-0.2 | str_h2=0.46 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.46 | str_k1=1.0 | str_k2=-0.13 | str_k3=-0.13 | tp_level=6916.5 | tp_index=1.0 | exit_price=6916.5 | risk_usd=127.5 | target_r=6.47 | r_result=6.2 | mfe_r=6.5 | mae_r=0.74 | giveback_r=0.26 | day_open_to_entry_pts=8.75 | pre60_move_pts=17.75 | dist_from_day_high_pts=47.25 | dist_from_day_low_pts=24.25 | after60_move_pts=28.75 | target_hit_after_exit=
- date=2026-07-02 | entry_et=10:45 | side=short | level= | kind= | entry=7555.5 | stop=7567.75 | target=7482.0 | risk_ticks=49.0 | target_ticks=294.0 | exit=target | exit_et=13:48 | mins_in_trade=182.7 | qty=2 | pnl=713.25 | partial_qty=1 | partial_pnl=347.25 | mae_ticks=14.0 | mfe_ticks=295.0 | heat_before_1R_ticks=9.0 | clean_entry=False | max_fav_by_close_ticks=304.0 | close_vs_entry_ticks=129.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=False | exit_ticks=286.5 | better_entry_30m_ticks=14.0 | best_exit_before_stop_ticks=304.0 | best_exit_et=13:59 | exit_capture_pct=94.0 | next_level=4H 06-30 18:00 high | next_level_ticks=19.0 | trade=2026-07-02 10:45 short | trigger_et=10:45 | limit_placed_et=10:45 | fill_et=10:45 | wait_mins=0.5 | C=0.33 | swing=7551.5 | S=12.25 | str_h1=0.6 | str_h2=-0.36 | str_h3=-0.01 | str_l1=0.5 | str_l2=1.0 | str_l3=0.03 | str_k1=1.0 | str_k2=-0.21 | str_k3=-0.39 | tp_level= | tp_index= | exit_price=7482.0 | risk_usd=122.5 | target_r=6.0 | r_result=5.82 | mfe_r=6.02 | mae_r=0.29 | giveback_r=0.17 | day_open_to_entry_pts=-0.25 | pre60_move_pts=30.25 | dist_from_day_high_pts=38.25 | dist_from_day_low_pts=11.75 | after60_move_pts=2.5 | target_hit_after_exit=
- date=2026-10-30 | entry_et=09:39 | side=short | level= | kind= | entry=7662.25 | stop=7670.5 | target=7612.75 | risk_ticks=33.0 | target_ticks=198.0 | exit=target | exit_et=12:51 | mins_in_trade=192.0 | qty=3 | pnl=713.0 | partial_qty=2 | partial_pnl=467.0 | mae_ticks=30.0 | mfe_ticks=199.0 | heat_before_1R_ticks=11.0 | clean_entry=False | max_fav_by_close_ticks=416.0 | close_vs_entry_ticks=190.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=191.33 | better_entry_30m_ticks=30.0 | best_exit_before_stop_ticks=416.0 | best_exit_et=14:52 | exit_capture_pct=46.0 | next_level= | next_level_ticks= | trade=2026-10-30 09:39 short | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:39 | wait_mins=4.1 | C=0.56 | swing=7664.0 | S=8.25 | str_h1=0.6 | str_h2=1.0 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.87 | str_k1=1.0 | str_k2=-0.97 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=7612.75 | risk_usd=123.75 | target_r=6.0 | r_result=5.76 | mfe_r=6.03 | mae_r=0.91 | giveback_r=0.23 | day_open_to_entry_pts=7.25 | pre60_move_pts=18.0 | dist_from_day_high_pts=7.75 | dist_from_day_low_pts=12.5 | after60_move_pts=18.5 | target_hit_after_exit=
- date=2026-02-12 | entry_et=09:51 | side=short | level= | kind= | entry=6976.5 | stop=6983.25 | target=6931.0 | risk_ticks=27.0 | target_ticks=182.0 | exit=target | exit_et=10:56 | mins_in_trade=64.9 | qty=3 | pnl=653.0 | partial_qty=2 | partial_pnl=427.0 | mae_ticks=10.0 | mfe_ticks=183.0 | heat_before_1R_ticks=10.0 | clean_entry=False | max_fav_by_close_ticks=538.0 | close_vs_entry_ticks=484.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=175.33 | better_entry_30m_ticks=10.0 | best_exit_before_stop_ticks=538.0 | best_exit_et=15:51 | exit_capture_pct=33.0 | next_level=4H 02-12 02:00 low | next_level_ticks=7.0 | trade=2026-02-12 09:51 short | trigger_et=09:50 | limit_placed_et=09:50 | fill_et=09:51 | wait_mins=1.4 | C=0.38 | swing=6973.5 | S=6.75 | str_h1=0.6 | str_h2=-0.57 | str_h3=-0.0 | str_l1=0.5 | str_l2=1.0 | str_l3=0.36 | str_k1=1.0 | str_k2=-0.02 | str_k3=-0.42 | tp_level=6931.0 | tp_index=0.0 | exit_price=6931.0 | risk_usd=101.25 | target_r=6.74 | r_result=6.45 | mfe_r=6.78 | mae_r=0.37 | giveback_r=0.28 | day_open_to_entry_pts=5.0 | pre60_move_pts=12.5 | dist_from_day_high_pts=16.25 | dist_from_day_low_pts=7.0 | after60_move_pts=58.0 | target_hit_after_exit=

### worst 5 trades
- date=2026-01-20 | entry_et=09:45 | side=long | level= | kind= | entry=6881.5 | stop=6872.5 | target=6935.5 | risk_ticks=36.0 | target_ticks=216.0 | exit=stop | exit_et=10:01 | mins_in_trade=16.4 | qty=3 | pnl=-143.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=36.0 | mfe_ticks=35.0 | heat_before_1R_ticks=63.0 | clean_entry=False | max_fav_by_close_ticks=93.0 | close_vs_entry_ticks=-226.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-37.0 | better_entry_30m_ticks=63.0 | best_exit_before_stop_ticks=35.0 | best_exit_et=09:52 | exit_capture_pct=-106.0 | next_level=4H 01-19 06:00 low | next_level_ticks=24.0 | trade=2026-01-20 09:45 long | trigger_et=09:45 | limit_placed_et=09:45 | fill_et=09:45 | wait_mins=0.4 | C=0.31 | swing=6887.25 | S=9.0 | str_h1=0.0 | str_h2=-1.0 | str_h3=0.11 | str_l1=0.5 | str_l2=1.0 | str_l3=0.44 | str_k1=1.0 | str_k2=-0.21 | str_k3=-0.46 | tp_level= | tp_index= | exit_price=6872.25 | risk_usd=135.0 | target_r=6.0 | r_result=-1.06 | mfe_r=0.97 | mae_r=1.0 | giveback_r=2.0 | day_open_to_entry_pts=9.75 | pre60_move_pts=18.5 | dist_from_day_high_pts=8.25 | dist_from_day_low_pts=10.5 | after60_move_pts=32.5 | target_hit_after_exit=False
- date=2026-07-01 | entry_et=09:46 | side=short | level= | kind= | entry=7520.75 | stop=7534.5 | target=7438.25 | risk_ticks=55.0 | target_ticks=330.0 | exit=stop | exit_et=09:58 | mins_in_trade=12.7 | qty=2 | pnl=-143.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=55.0 | mfe_ticks=13.0 | heat_before_1R_ticks=233.0 | clean_entry=False | max_fav_by_close_ticks=13.0 | close_vs_entry_ticks=-104.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-56.0 | better_entry_30m_ticks=126.0 | best_exit_before_stop_ticks=13.0 | best_exit_et=09:47 | exit_capture_pct=-431.0 | next_level=4H 06-30 22:00 low | next_level_ticks=13.0 | trade=2026-07-01 09:46 short | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:46 | wait_mins=11.1 | C=0.44 | swing=7510.5 | S=13.75 | str_h1=0.2 | str_h2=0.35 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.34 | str_k1=1.0 | str_k2=-0.94 | str_k3=-0.36 | tp_level= | tp_index= | exit_price=7534.75 | risk_usd=137.5 | target_r=6.0 | r_result=-1.04 | mfe_r=0.24 | mae_r=1.0 | giveback_r=1.25 | day_open_to_entry_pts=11.5 | pre60_move_pts=21.0 | dist_from_day_high_pts=13.25 | dist_from_day_low_pts=15.0 | after60_move_pts=2.75 | target_hit_after_exit=False
- date=2026-11-18 | entry_et=09:58 | side=short | level= | kind= | entry=7363.5 | stop=7377.25 | target=7281.0 | risk_ticks=55.0 | target_ticks=330.0 | exit=stop | exit_et=10:00 | mins_in_trade=2.0 | qty=2 | pnl=-143.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=56.0 | mfe_ticks=5.0 | heat_before_1R_ticks=97.0 | clean_entry=False | max_fav_by_close_ticks=233.0 | close_vs_entry_ticks=59.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-56.0 | better_entry_30m_ticks=97.0 | best_exit_before_stop_ticks=5.0 | best_exit_et=09:58 | exit_capture_pct=-1120.0 | next_level=4H 11-17 14:00 low | next_level_ticks=187.0 | trade=2026-11-18 09:58 short | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:58 | wait_mins=18.1 | C=0.39 | swing=7362.25 | S=13.75 | str_h1=-0.2 | str_h2=-0.12 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.07 | str_k1=1.0 | str_k2=-0.79 | str_k3=0.68 | tp_level= | tp_index= | exit_price=7377.5 | risk_usd=137.5 | target_r=6.0 | r_result=-1.04 | mfe_r=0.09 | mae_r=1.02 | giveback_r=1.11 | day_open_to_entry_pts=8.0 | pre60_move_pts=29.0 | dist_from_day_high_pts=25.25 | dist_from_day_low_pts=40.25 | after60_move_pts=56.5 | target_hit_after_exit=False
- date=2025-12-11 | entry_et=10:35 | side=long | level= | kind= | entry=6876.0 | stop=6869.5 | target=6915.0 | risk_ticks=26.0 | target_ticks=156.0 | exit=stop | exit_et=10:48 | mins_in_trade=13.0 | qty=4 | pnl=-141.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=29.0 | mfe_ticks=14.0 | heat_before_1R_ticks=75.0 | clean_entry=False | max_fav_by_close_ticks=133.0 | close_vs_entry_ticks=108.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-27.0 | better_entry_30m_ticks=75.0 | best_exit_before_stop_ticks=14.0 | best_exit_et=10:39 | exit_capture_pct=-193.0 | next_level=4H 12-11 06:00 high | next_level_ticks=4.0 | trade=2025-12-11 10:35 long | trigger_et=10:25 | limit_placed_et=10:25 | fill_et=10:35 | wait_mins=10.0 | C=0.35 | swing=6875.25 | S=6.5 | str_h1=0.0 | str_h2=-0.62 | str_h3=0.37 | str_l1=0.5 | str_l2=1.0 | str_l3=0.34 | str_k1=1.0 | str_k2=-0.74 | str_k3=-0.09 | tp_level= | tp_index= | exit_price=6869.25 | risk_usd=130.0 | target_r=6.0 | r_result=-1.08 | mfe_r=0.54 | mae_r=1.12 | giveback_r=1.58 | day_open_to_entry_pts=8.0 | pre60_move_pts=11.0 | dist_from_day_high_pts=8.75 | dist_from_day_low_pts=38.0 | after60_move_pts=17.25 | target_hit_after_exit=False
- date=2026-01-28 | entry_et=14:30 | side=short | level= | kind= | entry=6999.5 | stop=7006.0 | target=6960.5 | risk_ticks=26.0 | target_ticks=156.0 | exit=stop | exit_et=14:30 | mins_in_trade=0.3 | qty=4 | pnl=-141.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=26.0 | mfe_ticks=4.0 | heat_before_1R_ticks=62.0 | clean_entry=False | max_fav_by_close_ticks=24.0 | close_vs_entry_ticks=-41.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-27.0 | better_entry_30m_ticks=53.0 | best_exit_before_stop_ticks=4.0 | best_exit_et=14:30 | exit_capture_pct=-675.0 | next_level=4H 01-27 10:00 low | next_level_ticks=6.0 | trade=2026-01-28 14:30 short | trigger_et=14:30 | limit_placed_et=14:30 | fill_et=14:30 | wait_mins=0.7 | C=0.35 | swing=6997.0 | S=6.5 | str_h1=0.2 | str_h2=-0.93 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.38 | str_k1=1.0 | str_k2=-0.95 | str_k3=-0.29 | tp_level= | tp_index= | exit_price=7006.25 | risk_usd=130.0 | target_r=6.0 | r_result=-1.08 | mfe_r=0.15 | mae_r=1.0 | giveback_r=1.19 | day_open_to_entry_pts=23.25 | pre60_move_pts=10.25 | dist_from_day_high_pts=31.5 | dist_from_day_low_pts=7.25 | after60_move_pts=12.75 | target_hit_after_exit=False

## Discrepancy audit

```
pnl_mismatch                       v7_guard_run8__own 0
pnl_mismatch                       v7_zone__own     0
pnl_mismatch                       v7_zone_run8__own 0
pnl_mismatch                       v7_zone_tp6__own 0
limit_fill_not_at_limit            v7_guard_run8__own 0
limit_fill_not_at_limit            v7_zone__own     0
limit_fill_not_at_limit            v7_zone_run8__own 0
limit_fill_not_at_limit            v7_zone_tp6__own 0
stop_slippage_exceeded             v7_guard_run8__own 0
stop_slippage_exceeded             v7_zone__own     0
stop_slippage_exceeded             v7_zone_run8__own 1
stop_slippage_exceeded             v7_zone_tp6__own 0
loss_over_cap                      v7_guard_run8__own 0
loss_over_cap                      v7_zone__own     0
loss_over_cap                      v7_zone_run8__own 0
loss_over_cap                      v7_zone_tp6__own 0
target_closer_than_min_r           v7_guard_run8__own 0
target_closer_than_min_r           v7_zone__own     0
target_closer_than_min_r           v7_zone_run8__own 0
target_closer_than_min_r           v7_zone_tp6__own 0
trigger_outside_killzone           v7_guard_run8__own 0
trigger_outside_killzone           v7_zone__own     0
trigger_outside_killzone           v7_zone_run8__own 0
trigger_outside_killzone           v7_zone_tp6__own 0
fill_outside_killzone              v7_guard_run8__own 2
fill_outside_killzone              v7_zone__own     2
fill_outside_killzone              v7_zone_run8__own 2
fill_outside_killzone              v7_zone_tp6__own 2
entry_at_or_after_flatten          v7_guard_run8__own 0
entry_at_or_after_flatten          v7_zone__own     0
entry_at_or_after_flatten          v7_zone_run8__own 0
entry_at_or_after_flatten          v7_zone_tp6__own 0
flatten_exit_off_time              v7_guard_run8__own 0
flatten_exit_off_time              v7_zone__own     0
flatten_exit_off_time              v7_zone_run8__own 0
flatten_exit_off_time              v7_zone_tp6__own 0
over_max_trades_per_day            v7_guard_run8__own 0
over_max_trades_per_day            v7_zone__own     0
over_max_trades_per_day            v7_zone_run8__own 0
over_max_trades_per_day            v7_zone_tp6__own 0
after_daily_loss_limit             v7_guard_run8__own 0
after_daily_loss_limit             v7_zone__own     0
after_daily_loss_limit             v7_zone_run8__own 0
after_daily_loss_limit             v7_zone_tp6__own 0
c_gate_violated                    v7_guard_run8__own 0
c_gate_violated                    v7_zone__own     0
c_gate_violated                    v7_zone_run8__own 0
c_gate_violated                    v7_zone_tp6__own 0
entry_without_exit                 v7_guard_run8__own 0
entry_without_exit                 v7_zone__own     0
entry_without_exit                 v7_zone_run8__own 0
entry_without_exit                 v7_zone_tp6__own 0
exit_without_entry                 v7_guard_run8__own 0
exit_without_entry                 v7_zone__own     0
exit_without_entry                 v7_zone_run8__own 0
exit_without_entry                 v7_zone_tp6__own 0
overlapping_positions              v7_guard_run8__own 0
overlapping_positions              v7_zone__own     0
overlapping_positions              v7_zone_run8__own 0
overlapping_positions              v7_zone_tp6__own 0
qty_not_risk_sized                 v7_guard_run8__own 0
qty_not_risk_sized                 v7_zone__own     0
qty_not_risk_sized                 v7_zone_run8__own 0
qty_not_risk_sized                 v7_zone_tp6__own 0
signal_side_mismatch               v7_guard_run8__own 0
signal_side_mismatch               v7_zone__own     0
signal_side_mismatch               v7_zone_run8__own 0
signal_side_mismatch               v7_zone_tp6__own 0
cross_model_plan_differs           all              476
```
