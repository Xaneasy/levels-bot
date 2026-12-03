# Trade analysis

## v5_blend__own

25 trades, net $328, win 32%, PF 1.22, avg R 0.09

### by exit
```
          n  win%    net$   avg$  avgR    PF
exit                                        
flatten   9    56   355.0   39.4  0.49  5.07
stop     13     0 -1411.0 -108.6 -1.05  0.00
target    3   100  1384.0  461.4  3.83   inf
```

### by hour
```
       n  win%    net$   avg$  avgR    PF
hour                                     
09     7    57  1119.0  159.9  1.36  4.02
10    13    31  -521.0  -40.1 -0.33  0.39
11     1     0  -104.0 -104.0 -1.03  0.00
13     3     0  -146.0  -48.6 -0.57  0.00
14     1     0   -20.0  -20.2 -0.20  0.00
```

### by side
```
        n  win%   net$  avg$  avgR    PF
side                                    
long   14    36  -43.0  -3.1  0.02  0.94
short  11    27  371.0  33.7  0.18  1.49
```

### by C_tercile
```
           n  win%   net$  avg$  avgR    PF
C_tercile                                  
low        9    22   57.0   6.3  0.07  1.12
mid        8    38  528.0  65.9  0.38  2.01
high       8    38 -256.0 -32.0 -0.18  0.48
```

### by with_day_move
```
                n  win%   net$  avg$  avgR    PF
with_day_move                                   
False           3     0 -146.0 -48.6 -0.57  0.00
True           22    36  474.0  21.5  0.18  1.35
```

### by wait_bin
```
           n  win%   net$   avg$  avgR    PF
wait_bin                                    
<=2m      11    36   96.0    8.8  0.18  1.16
2-5m       7    57  852.0  121.6  0.98  4.02
5-10m      4     0 -322.0  -80.4 -0.84  0.00
10-20m     1     0  -82.0  -81.5 -1.03  0.00
20-30m     2     0 -217.0 -108.5 -1.04  0.00
```

### by weekday
```
           n  win%   net$   avg$  avgR    PF
weekday                                     
Friday     3    67  139.0   46.3  0.54  6.50
Monday     2    50  312.0  155.9  1.41  4.71
Thursday   4    25 -222.0  -55.4 -0.34  0.38
Tuesday    8    12 -483.0  -60.3 -0.53  0.23
Wednesday  8    38  582.0   72.7  0.43  2.42
```

### lead-up medians, winners (8) vs losers (17)
```
                        winners  losers
day_open_to_entry_pts      8.38    5.00
pre60_move_pts             8.88    8.75
dist_from_day_high_pts     3.88   11.00
dist_from_day_low_pts      7.38   10.00
wait_mins                  1.65    4.30
C                          0.38    0.37
risk_usd                  90.62  101.25
target_r                   4.00    4.00
heat_before_1R_ticks       9.00   91.00
```

### best 5 trades
- date=2025-09-24 | entry_et=09:43 | side=short | level= | kind= | entry=6720.5 | stop=6729.25 | target=6685.5 | risk_ticks=35.0 | target_ticks=140.0 | exit=target | exit_et=11:58 | mins_in_trade=135.0 | qty=3 | pnl=500.5 | partial_qty=2 | partial_pnl=327.0 | mae_ticks=1.0 | mfe_ticks=141.0 | heat_before_1R_ticks=1.0 | clean_entry=True | max_fav_by_close_ticks=170.0 | close_vs_entry_ticks=108.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=134.67 | better_entry_30m_ticks=1.0 | best_exit_before_stop_ticks=170.0 | best_exit_et=12:12 | exit_capture_pct=79 | next_level=4H 09-23 14:00 high | next_level_ticks=7.0 | trade=2025-09-24 09:43 short | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:43 | wait_mins=3.4 | C=0.37 | swing=6721.5 | S=8.75 | str_h1=0.6 | str_h2=-0.42 | str_h3=0.1 | str_l1=0.5 | str_l2=1.0 | str_l3=0.13 | str_k1=1.0 | str_k2=-0.21 | str_k3=-0.36 | tp_level= | tp_index= | exit_price=6685.5 | risk_usd=131.25 | target_r=4.0 | r_result=3.81 | mfe_r=4.03 | mae_r=0.03 | giveback_r=0.18 | day_open_to_entry_pts=6.75 | pre60_move_pts=7.25 | dist_from_day_high_pts=8.0 | dist_from_day_low_pts=3.25 | after60_move_pts=7.5 | target_hit_after_exit=
- date=2025-08-20 | entry_et=09:42 | side=short | level= | kind= | entry=6421.75 | stop=6430.25 | target=6387.75 | risk_ticks=34.0 | target_ticks=136.0 | exit=target | exit_et=09:56 | mins_in_trade=13.4 | qty=3 | pnl=488.0 | partial_qty=2 | partial_pnl=319.5 | mae_ticks=4.0 | mfe_ticks=139.0 | heat_before_1R_ticks=4.0 | clean_entry=True | max_fav_by_close_ticks=236.0 | close_vs_entry_ticks=-0.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=131.33 | better_entry_30m_ticks=4.0 | best_exit_before_stop_ticks=236.0 | best_exit_et=10:53 | exit_capture_pct=56 | next_level=4H 08-19 22:00 high | next_level_ticks=4.0 | trade=2025-08-20 09:42 short | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:42 | wait_mins=2.8 | C=0.37 | swing=6421.5 | S=8.5 | str_h1=-0.2 | str_h2=0.17 | str_h3=0.16 | str_l1=0.5 | str_l2=1.0 | str_l3=0.28 | str_k1=1.0 | str_k2=-0.31 | str_k3=-0.43 | tp_level= | tp_index= | exit_price=6387.75 | risk_usd=127.5 | target_r=4.0 | r_result=3.83 | mfe_r=4.09 | mae_r=0.12 | giveback_r=0.23 | day_open_to_entry_pts=6.25 | pre60_move_pts=4.5 | dist_from_day_high_pts=9.0 | dist_from_day_low_pts=6.25 | after60_move_pts=25.0 | target_hit_after_exit=
- date=2025-09-22 | entry_et=09:35 | side=long | level= | kind= | entry=6709.0 | stop=6698.75 | target=6750.0 | risk_ticks=41.0 | target_ticks=164.0 | exit=target | exit_et=13:31 | mins_in_trade=235.4 | qty=2 | pnl=395.75 | partial_qty=1 | partial_pnl=192.25 | mae_ticks=12.0 | mfe_ticks=165.0 | heat_before_1R_ticks=12.0 | clean_entry=False | max_fav_by_close_ticks=191.0 | close_vs_entry_ticks=182.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=159.5 | better_entry_30m_ticks=12.0 | best_exit_before_stop_ticks=191.0 | best_exit_et=15:15 | exit_capture_pct=84 | next_level=4H 09-21 18:00 low | next_level_ticks=6.0 | trade=2025-09-22 09:35 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:35 | wait_mins=1.0 | C=0.33 | swing=6708.5 | S=10.25 | str_h1=-0.2 | str_h2=-0.71 | str_h3=0.08 | str_l1=0.5 | str_l2=1.0 | str_l3=0.53 | str_k1=1.0 | str_k2=-0.15 | str_k3=-0.4 | tp_level= | tp_index= | exit_price=6750.0 | risk_usd=102.5 | target_r=4.0 | r_result=3.86 | mfe_r=4.02 | mae_r=0.29 | giveback_r=0.13 | day_open_to_entry_pts=3.0 | pre60_move_pts=10.5 | dist_from_day_high_pts=3.0 | dist_from_day_low_pts=3.25 | after60_move_pts=2.0 | target_hit_after_exit=
- date=2025-10-07 | entry_et=10:32 | side=short | level= | kind= | entry=6786.5 | stop=6803.25 | target=6719.5 | risk_ticks=67.0 | target_ticks=268.0 | exit=flatten | exit_et=15:15 | mins_in_trade=282.7 | qty=1 | pnl=142.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=9.0 | mfe_ticks=157.0 | heat_before_1R_ticks=9.0 | clean_entry=False | max_fav_by_close_ticks=157.0 | close_vs_entry_ticks=91.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=115.0 | better_entry_30m_ticks=9.0 | best_exit_before_stop_ticks=157.0 | best_exit_et=11:51 | exit_capture_pct=73 | next_level=4H 10-07 06:00 low | next_level_ticks=9.0 | trade=2025-10-07 10:32 short | trigger_et=10:30 | limit_placed_et=10:30 | fill_et=10:32 | wait_mins=2.3 | C=0.32 | swing=6784.75 | S=16.75 | str_h1=-0.6 | str_h2=-0.56 | str_h3=0.15 | str_l1=0.5 | str_l2=1.0 | str_l3=0.55 | str_k1=1.0 | str_k2=-0.3 | str_k3=-0.36 | tp_level= | tp_index= | exit_price=6757.75 | risk_usd=83.75 | target_r=4.0 | r_result=1.7 | mfe_r=2.34 | mae_r=0.13 | giveback_r=0.63 | day_open_to_entry_pts=10.75 | pre60_move_pts=11.25 | dist_from_day_high_pts=15.25 | dist_from_day_low_pts=2.75 | after60_move_pts=2.0 | target_hit_after_exit=
- date=2025-09-04 | entry_et=10:40 | side=long | level= | kind= | entry=6476.0 | stop=6460.75 | target=6537.0 | risk_ticks=61.0 | target_ticks=244.0 | exit=flatten | exit_et=15:15 | mins_in_trade=274.8 | qty=1 | pnl=133.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=9.0 | mfe_ticks=113.0 | heat_before_1R_ticks=9.0 | clean_entry=False | max_fav_by_close_ticks=133.0 | close_vs_entry_ticks=129.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=108.0 | better_entry_30m_ticks=9.0 | best_exit_before_stop_ticks=133.0 | best_exit_et=15:54 | exit_capture_pct=81 | next_level= | next_level_ticks= | trade=2025-09-04 10:40 long | trigger_et=10:40 | limit_placed_et=10:40 | fill_et=10:40 | wait_mins=0.2 | C=0.5 | swing=6474.75 | S=15.25 | str_h1=1.0 | str_h2=0.38 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.55 | str_k1=1.0 | str_k2=-0.86 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=6503.0 | risk_usd=76.25 | target_r=4.0 | r_result=1.75 | mfe_r=1.85 | mae_r=0.15 | giveback_r=0.08 | day_open_to_entry_pts=10.25 | pre60_move_pts=5.25 | dist_from_day_high_pts=3.25 | dist_from_day_low_pts=19.75 | after60_move_pts=9.75 | target_hit_after_exit=

### worst 5 trades
- date=2025-08-19 | entry_et=09:37 | side=short | level= | kind= | entry=6461.25 | stop=6469.25 | target=6429.25 | risk_ticks=32.0 | target_ticks=128.0 | exit=stop | exit_et=09:42 | mins_in_trade=4.4 | qty=3 | pnl=-128.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=32.0 | mfe_ticks=6.0 | heat_before_1R_ticks=60.0 | clean_entry=False | max_fav_by_close_ticks=168.0 | close_vs_entry_ticks=155.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=True | with_day_move=True | exit_ticks=-33.0 | better_entry_30m_ticks=60.0 | best_exit_before_stop_ticks=6.0 | best_exit_et=09:38 | exit_capture_pct=-550 | next_level=4H 08-18 14:00 low | next_level_ticks=5.0 | trade=2025-08-19 09:37 short | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:37 | wait_mins=2.8 | C=0.46 | swing=6459.5 | S=8.0 | str_h1=0.2 | str_h2=0.28 | str_h3=0.4 | str_l1=0.5 | str_l2=1.0 | str_l3=0.62 | str_k1=1.0 | str_k2=-0.81 | str_k3=-0.44 | tp_level= | tp_index= | exit_price=6469.5 | risk_usd=120.0 | target_r=4.0 | r_result=-1.07 | mfe_r=0.19 | mae_r=1.0 | giveback_r=1.22 | day_open_to_entry_pts=5.0 | pre60_move_pts=10.75 | dist_from_day_high_pts=6.5 | dist_from_day_low_pts=6.5 | after60_move_pts=11.25 | target_hit_after_exit=True
- date=2025-08-21 | entry_et=10:25 | side=long | level= | kind= | entry=6408.0 | stop=6383.25 | target=6507.0 | risk_ticks=99.0 | target_ticks=396.0 | exit=stop | exit_et=12:01 | mins_in_trade=95.6 | qty=1 | pnl=-126.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=99.0 | mfe_ticks=17.0 | heat_before_1R_ticks=151.0 | clean_entry=False | max_fav_by_close_ticks=17.0 | close_vs_entry_ticks=-76.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-100.0 | better_entry_30m_ticks=59.0 | best_exit_before_stop_ticks=17.0 | best_exit_et=10:29 | exit_capture_pct=-588 | next_level=4H 08-19 22:00 low | next_level_ticks=4.0 | trade=2025-08-21 10:25 long | trigger_et=10:25 | limit_placed_et=10:25 | fill_et=10:25 | wait_mins=0.7 | C=0.37 | swing=6408.25 | S=24.75 | str_h1=0.6 | str_h2=-0.54 | str_h3=0.22 | str_l1=0.5 | str_l2=1.0 | str_l3=0.33 | str_k1=1.0 | str_k2=-0.55 | str_k3=-0.46 | tp_level= | tp_index= | exit_price=6383.0 | risk_usd=123.75 | target_r=4.0 | r_result=-1.02 | mfe_r=0.17 | mae_r=1.0 | giveback_r=1.18 | day_open_to_entry_pts=12.75 | pre60_move_pts=17.75 | dist_from_day_high_pts=2.5 | dist_from_day_low_pts=32.5 | after60_move_pts=9.75 | target_hit_after_exit=False
- date=2025-09-23 | entry_et=09:36 | side=long | level= | kind= | entry=6752.0 | stop=6747.5 | target=6770.0 | risk_ticks=18.0 | target_ticks=72.0 | exit=stop | exit_et=10:03 | mins_in_trade=26.9 | qty=5 | pnl=-126.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=18.0 | mfe_ticks=18.0 | heat_before_1R_ticks=14.0 | clean_entry=False | max_fav_by_close_ticks=18.0 | close_vs_entry_ticks=-140.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-19.0 | better_entry_30m_ticks=18.0 | best_exit_before_stop_ticks=18.0 | best_exit_et=09:53 | exit_capture_pct=-106 | next_level=4H 09-22 18:00 high | next_level_ticks=5.0 | trade=2025-09-23 09:36 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:36 | wait_mins=1.9 | C=0.42 | swing=6752.75 | S=4.5 | str_h1=0.2 | str_h2=-0.06 | str_h3=0.38 | str_l1=0.5 | str_l2=1.0 | str_l3=0.52 | str_k1=1.0 | str_k2=-0.73 | str_k3=-0.4 | tp_level= | tp_index= | exit_price=6747.25 | risk_usd=112.5 | target_r=4.0 | r_result=-1.12 | mfe_r=1.0 | mae_r=1.0 | giveback_r=2.06 | day_open_to_entry_pts=1.75 | pre60_move_pts=3.25 | dist_from_day_high_pts=3.0 | dist_from_day_low_pts=3.0 | after60_move_pts=8.25 | target_hit_after_exit=False
- date=2025-09-30 | entry_et=10:41 | side=short | level= | kind= | entry=6699.75 | stop=6711.0 | target=6654.75 | risk_ticks=45.0 | target_ticks=180.0 | exit=stop | exit_et=10:55 | mins_in_trade=13.9 | qty=2 | pnl=-118.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=45.0 | mfe_ticks=11.0 | heat_before_1R_ticks=175.0 | clean_entry=False | max_fav_by_close_ticks=27.0 | close_vs_entry_ticks=-164.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-46.0 | better_entry_30m_ticks=56.0 | best_exit_before_stop_ticks=11.0 | best_exit_et=10:43 | exit_capture_pct=-418 | next_level=4H 09-28 18:00 low | next_level_ticks=12.0 | trade=2025-09-30 10:41 short | trigger_et=10:40 | limit_placed_et=10:40 | fill_et=10:41 | wait_mins=1.9 | C=0.43 | swing=6696.75 | S=11.25 | str_h1=0.4 | str_h2=0.43 | str_h3=0.47 | str_l1=0.5 | str_l2=1.0 | str_l3=0.4 | str_k1=1.0 | str_k2=-0.93 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=6711.25 | risk_usd=112.5 | target_r=4.0 | r_result=-1.05 | mfe_r=0.24 | mae_r=1.0 | giveback_r=1.27 | day_open_to_entry_pts=7.0 | pre60_move_pts=8.75 | dist_from_day_high_pts=13.25 | dist_from_day_low_pts=5.75 | after60_move_pts=18.25 | target_hit_after_exit=False
- date=2025-08-06 | entry_et=09:44 | side=short | level= | kind= | entry=6333.25 | stop=6344.25 | target=6289.25 | risk_ticks=44.0 | target_ticks=176.0 | exit=stop | exit_et=09:55 | mins_in_trade=10.8 | qty=2 | pnl=-115.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=44.0 | mfe_ticks=17.0 | heat_before_1R_ticks=185.0 | clean_entry=False | max_fav_by_close_ticks=30.0 | close_vs_entry_ticks=-158.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-45.0 | better_entry_30m_ticks=71.0 | best_exit_before_stop_ticks=17.0 | best_exit_et=09:51 | exit_capture_pct=-265 | next_level=4H 08-05 22:00 low | next_level_ticks=7.0 | trade=2025-08-06 09:44 short | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:44 | wait_mins=4.5 | C=0.38 | swing=6330.75 | S=11.0 | str_h1=0.4 | str_h2=-0.35 | str_h3=0.15 | str_l1=0.5 | str_l2=1.0 | str_l3=0.22 | str_k1=1.0 | str_k2=-0.3 | str_k3=-0.23 | tp_level= | tp_index= | exit_price=6344.5 | risk_usd=110.0 | target_r=4.0 | r_result=-1.05 | mfe_r=0.39 | mae_r=1.0 | giveback_r=1.41 | day_open_to_entry_pts=1.75 | pre60_move_pts=6.5 | dist_from_day_high_pts=5.75 | dist_from_day_low_pts=6.0 | after60_move_pts=18.75 | target_hit_after_exit=False

## v7_guard__own

25 trades, net $328, win 32%, PF 1.22, avg R 0.09

### by exit
```
          n  win%    net$   avg$  avgR    PF
exit                                        
flatten   9    56   355.0   39.4  0.49  5.07
stop     13     0 -1411.0 -108.6 -1.05  0.00
target    3   100  1384.0  461.4  3.83   inf
```

### by hour
```
       n  win%    net$   avg$  avgR    PF
hour                                     
09     7    57  1119.0  159.9  1.36  4.02
10    13    31  -521.0  -40.1 -0.33  0.39
11     1     0  -104.0 -104.0 -1.03  0.00
13     3     0  -146.0  -48.6 -0.57  0.00
14     1     0   -20.0  -20.2 -0.20  0.00
```

### by side
```
        n  win%   net$  avg$  avgR    PF
side                                    
long   14    36  -43.0  -3.1  0.02  0.94
short  11    27  371.0  33.7  0.18  1.49
```

### by C_tercile
```
           n  win%   net$  avg$  avgR    PF
C_tercile                                  
low        9    22   57.0   6.3  0.07  1.12
mid        8    38  528.0  65.9  0.38  2.01
high       8    38 -256.0 -32.0 -0.18  0.48
```

### by with_day_move
```
                n  win%   net$  avg$  avgR    PF
with_day_move                                   
False           3     0 -146.0 -48.6 -0.57  0.00
True           22    36  474.0  21.5  0.18  1.35
```

### by wait_bin
```
           n  win%   net$   avg$  avgR    PF
wait_bin                                    
<=2m      11    36   96.0    8.8  0.18  1.16
2-5m       7    57  852.0  121.6  0.98  4.02
5-10m      4     0 -322.0  -80.4 -0.84  0.00
10-20m     1     0  -82.0  -81.5 -1.03  0.00
20-30m     2     0 -217.0 -108.5 -1.04  0.00
```

### by weekday
```
           n  win%   net$   avg$  avgR    PF
weekday                                     
Friday     3    67  139.0   46.3  0.54  6.50
Monday     2    50  312.0  155.9  1.41  4.71
Thursday   4    25 -222.0  -55.4 -0.34  0.38
Tuesday    8    12 -483.0  -60.3 -0.53  0.23
Wednesday  8    38  582.0   72.7  0.43  2.42
```

### lead-up medians, winners (8) vs losers (17)
```
                        winners  losers
day_open_to_entry_pts      8.38    5.00
pre60_move_pts             8.88    8.75
dist_from_day_high_pts     3.88   11.00
dist_from_day_low_pts      7.38   10.00
wait_mins                  1.65    4.30
C                          0.38    0.37
risk_usd                  90.62  101.25
target_r                   4.00    4.00
heat_before_1R_ticks       9.00   91.00
```

### best 5 trades
- date=2025-09-24 | entry_et=09:43 | side=short | level= | kind= | entry=6720.5 | stop=6729.25 | target=6685.5 | risk_ticks=35.0 | target_ticks=140.0 | exit=target | exit_et=11:58 | mins_in_trade=135.0 | qty=3 | pnl=500.5 | partial_qty=2 | partial_pnl=327.0 | mae_ticks=1.0 | mfe_ticks=141.0 | heat_before_1R_ticks=1.0 | clean_entry=True | max_fav_by_close_ticks=170.0 | close_vs_entry_ticks=108.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=134.67 | better_entry_30m_ticks=1.0 | best_exit_before_stop_ticks=170.0 | best_exit_et=12:12 | exit_capture_pct=79 | next_level=4H 09-23 14:00 high | next_level_ticks=7.0 | trade=2025-09-24 09:43 short | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:43 | wait_mins=3.4 | C=0.37 | swing=6721.5 | S=8.75 | str_h1=0.6 | str_h2=-0.42 | str_h3=0.1 | str_l1=0.5 | str_l2=1.0 | str_l3=0.13 | str_k1=1.0 | str_k2=-0.21 | str_k3=-0.36 | tp_level= | tp_index= | exit_price=6685.5 | risk_usd=131.25 | target_r=4.0 | r_result=3.81 | mfe_r=4.03 | mae_r=0.03 | giveback_r=0.18 | day_open_to_entry_pts=6.75 | pre60_move_pts=7.25 | dist_from_day_high_pts=8.0 | dist_from_day_low_pts=3.25 | after60_move_pts=7.5 | target_hit_after_exit=
- date=2025-08-20 | entry_et=09:42 | side=short | level= | kind= | entry=6421.75 | stop=6430.25 | target=6387.75 | risk_ticks=34.0 | target_ticks=136.0 | exit=target | exit_et=09:56 | mins_in_trade=13.4 | qty=3 | pnl=488.0 | partial_qty=2 | partial_pnl=319.5 | mae_ticks=4.0 | mfe_ticks=139.0 | heat_before_1R_ticks=4.0 | clean_entry=True | max_fav_by_close_ticks=236.0 | close_vs_entry_ticks=-0.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=131.33 | better_entry_30m_ticks=4.0 | best_exit_before_stop_ticks=236.0 | best_exit_et=10:53 | exit_capture_pct=56 | next_level=4H 08-19 22:00 high | next_level_ticks=4.0 | trade=2025-08-20 09:42 short | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:42 | wait_mins=2.8 | C=0.37 | swing=6421.5 | S=8.5 | str_h1=-0.2 | str_h2=0.17 | str_h3=0.16 | str_l1=0.5 | str_l2=1.0 | str_l3=0.28 | str_k1=1.0 | str_k2=-0.31 | str_k3=-0.43 | tp_level= | tp_index= | exit_price=6387.75 | risk_usd=127.5 | target_r=4.0 | r_result=3.83 | mfe_r=4.09 | mae_r=0.12 | giveback_r=0.23 | day_open_to_entry_pts=6.25 | pre60_move_pts=4.5 | dist_from_day_high_pts=9.0 | dist_from_day_low_pts=6.25 | after60_move_pts=25.0 | target_hit_after_exit=
- date=2025-09-22 | entry_et=09:35 | side=long | level= | kind= | entry=6709.0 | stop=6698.75 | target=6750.0 | risk_ticks=41.0 | target_ticks=164.0 | exit=target | exit_et=13:31 | mins_in_trade=235.4 | qty=2 | pnl=395.75 | partial_qty=1 | partial_pnl=192.25 | mae_ticks=12.0 | mfe_ticks=165.0 | heat_before_1R_ticks=12.0 | clean_entry=False | max_fav_by_close_ticks=191.0 | close_vs_entry_ticks=182.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=159.5 | better_entry_30m_ticks=12.0 | best_exit_before_stop_ticks=191.0 | best_exit_et=15:15 | exit_capture_pct=84 | next_level=4H 09-21 18:00 low | next_level_ticks=6.0 | trade=2025-09-22 09:35 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:35 | wait_mins=1.0 | C=0.33 | swing=6708.5 | S=10.25 | str_h1=-0.2 | str_h2=-0.71 | str_h3=0.08 | str_l1=0.5 | str_l2=1.0 | str_l3=0.53 | str_k1=1.0 | str_k2=-0.15 | str_k3=-0.4 | tp_level= | tp_index= | exit_price=6750.0 | risk_usd=102.5 | target_r=4.0 | r_result=3.86 | mfe_r=4.02 | mae_r=0.29 | giveback_r=0.13 | day_open_to_entry_pts=3.0 | pre60_move_pts=10.5 | dist_from_day_high_pts=3.0 | dist_from_day_low_pts=3.25 | after60_move_pts=2.0 | target_hit_after_exit=
- date=2025-10-07 | entry_et=10:32 | side=short | level= | kind= | entry=6786.5 | stop=6803.25 | target=6719.5 | risk_ticks=67.0 | target_ticks=268.0 | exit=flatten | exit_et=15:15 | mins_in_trade=282.7 | qty=1 | pnl=142.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=9.0 | mfe_ticks=157.0 | heat_before_1R_ticks=9.0 | clean_entry=False | max_fav_by_close_ticks=157.0 | close_vs_entry_ticks=91.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=115.0 | better_entry_30m_ticks=9.0 | best_exit_before_stop_ticks=157.0 | best_exit_et=11:51 | exit_capture_pct=73 | next_level=4H 10-07 06:00 low | next_level_ticks=9.0 | trade=2025-10-07 10:32 short | trigger_et=10:30 | limit_placed_et=10:30 | fill_et=10:32 | wait_mins=2.3 | C=0.32 | swing=6784.75 | S=16.75 | str_h1=-0.6 | str_h2=-0.56 | str_h3=0.15 | str_l1=0.5 | str_l2=1.0 | str_l3=0.55 | str_k1=1.0 | str_k2=-0.3 | str_k3=-0.36 | tp_level= | tp_index= | exit_price=6757.75 | risk_usd=83.75 | target_r=4.0 | r_result=1.7 | mfe_r=2.34 | mae_r=0.13 | giveback_r=0.63 | day_open_to_entry_pts=10.75 | pre60_move_pts=11.25 | dist_from_day_high_pts=15.25 | dist_from_day_low_pts=2.75 | after60_move_pts=2.0 | target_hit_after_exit=
- date=2025-09-04 | entry_et=10:40 | side=long | level= | kind= | entry=6476.0 | stop=6460.75 | target=6537.0 | risk_ticks=61.0 | target_ticks=244.0 | exit=flatten | exit_et=15:15 | mins_in_trade=274.8 | qty=1 | pnl=133.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=9.0 | mfe_ticks=113.0 | heat_before_1R_ticks=9.0 | clean_entry=False | max_fav_by_close_ticks=133.0 | close_vs_entry_ticks=129.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=108.0 | better_entry_30m_ticks=9.0 | best_exit_before_stop_ticks=133.0 | best_exit_et=15:54 | exit_capture_pct=81 | next_level= | next_level_ticks= | trade=2025-09-04 10:40 long | trigger_et=10:40 | limit_placed_et=10:40 | fill_et=10:40 | wait_mins=0.2 | C=0.5 | swing=6474.75 | S=15.25 | str_h1=1.0 | str_h2=0.38 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.55 | str_k1=1.0 | str_k2=-0.86 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=6503.0 | risk_usd=76.25 | target_r=4.0 | r_result=1.75 | mfe_r=1.85 | mae_r=0.15 | giveback_r=0.08 | day_open_to_entry_pts=10.25 | pre60_move_pts=5.25 | dist_from_day_high_pts=3.25 | dist_from_day_low_pts=19.75 | after60_move_pts=9.75 | target_hit_after_exit=

### worst 5 trades
- date=2025-08-19 | entry_et=09:37 | side=short | level= | kind= | entry=6461.25 | stop=6469.25 | target=6429.25 | risk_ticks=32.0 | target_ticks=128.0 | exit=stop | exit_et=09:42 | mins_in_trade=4.4 | qty=3 | pnl=-128.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=32.0 | mfe_ticks=6.0 | heat_before_1R_ticks=60.0 | clean_entry=False | max_fav_by_close_ticks=168.0 | close_vs_entry_ticks=155.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=True | with_day_move=True | exit_ticks=-33.0 | better_entry_30m_ticks=60.0 | best_exit_before_stop_ticks=6.0 | best_exit_et=09:38 | exit_capture_pct=-550 | next_level=4H 08-18 14:00 low | next_level_ticks=5.0 | trade=2025-08-19 09:37 short | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:37 | wait_mins=2.8 | C=0.46 | swing=6459.5 | S=8.0 | str_h1=0.2 | str_h2=0.28 | str_h3=0.4 | str_l1=0.5 | str_l2=1.0 | str_l3=0.62 | str_k1=1.0 | str_k2=-0.81 | str_k3=-0.44 | tp_level= | tp_index= | exit_price=6469.5 | risk_usd=120.0 | target_r=4.0 | r_result=-1.07 | mfe_r=0.19 | mae_r=1.0 | giveback_r=1.22 | day_open_to_entry_pts=5.0 | pre60_move_pts=10.75 | dist_from_day_high_pts=6.5 | dist_from_day_low_pts=6.5 | after60_move_pts=11.25 | target_hit_after_exit=True
- date=2025-08-21 | entry_et=10:25 | side=long | level= | kind= | entry=6408.0 | stop=6383.25 | target=6507.0 | risk_ticks=99.0 | target_ticks=396.0 | exit=stop | exit_et=12:01 | mins_in_trade=95.6 | qty=1 | pnl=-126.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=99.0 | mfe_ticks=17.0 | heat_before_1R_ticks=151.0 | clean_entry=False | max_fav_by_close_ticks=17.0 | close_vs_entry_ticks=-76.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-100.0 | better_entry_30m_ticks=59.0 | best_exit_before_stop_ticks=17.0 | best_exit_et=10:29 | exit_capture_pct=-588 | next_level=4H 08-19 22:00 low | next_level_ticks=4.0 | trade=2025-08-21 10:25 long | trigger_et=10:25 | limit_placed_et=10:25 | fill_et=10:25 | wait_mins=0.7 | C=0.37 | swing=6408.25 | S=24.75 | str_h1=0.6 | str_h2=-0.54 | str_h3=0.22 | str_l1=0.5 | str_l2=1.0 | str_l3=0.33 | str_k1=1.0 | str_k2=-0.55 | str_k3=-0.46 | tp_level= | tp_index= | exit_price=6383.0 | risk_usd=123.75 | target_r=4.0 | r_result=-1.02 | mfe_r=0.17 | mae_r=1.0 | giveback_r=1.18 | day_open_to_entry_pts=12.75 | pre60_move_pts=17.75 | dist_from_day_high_pts=2.5 | dist_from_day_low_pts=32.5 | after60_move_pts=9.75 | target_hit_after_exit=False
- date=2025-09-23 | entry_et=09:36 | side=long | level= | kind= | entry=6752.0 | stop=6747.5 | target=6770.0 | risk_ticks=18.0 | target_ticks=72.0 | exit=stop | exit_et=10:03 | mins_in_trade=26.9 | qty=5 | pnl=-126.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=18.0 | mfe_ticks=18.0 | heat_before_1R_ticks=14.0 | clean_entry=False | max_fav_by_close_ticks=18.0 | close_vs_entry_ticks=-140.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-19.0 | better_entry_30m_ticks=18.0 | best_exit_before_stop_ticks=18.0 | best_exit_et=09:53 | exit_capture_pct=-106 | next_level=4H 09-22 18:00 high | next_level_ticks=5.0 | trade=2025-09-23 09:36 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:36 | wait_mins=1.9 | C=0.42 | swing=6752.75 | S=4.5 | str_h1=0.2 | str_h2=-0.06 | str_h3=0.38 | str_l1=0.5 | str_l2=1.0 | str_l3=0.52 | str_k1=1.0 | str_k2=-0.73 | str_k3=-0.4 | tp_level= | tp_index= | exit_price=6747.25 | risk_usd=112.5 | target_r=4.0 | r_result=-1.12 | mfe_r=1.0 | mae_r=1.0 | giveback_r=2.06 | day_open_to_entry_pts=1.75 | pre60_move_pts=3.25 | dist_from_day_high_pts=3.0 | dist_from_day_low_pts=3.0 | after60_move_pts=8.25 | target_hit_after_exit=False
- date=2025-09-30 | entry_et=10:41 | side=short | level= | kind= | entry=6699.75 | stop=6711.0 | target=6654.75 | risk_ticks=45.0 | target_ticks=180.0 | exit=stop | exit_et=10:55 | mins_in_trade=13.9 | qty=2 | pnl=-118.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=45.0 | mfe_ticks=11.0 | heat_before_1R_ticks=175.0 | clean_entry=False | max_fav_by_close_ticks=27.0 | close_vs_entry_ticks=-164.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-46.0 | better_entry_30m_ticks=56.0 | best_exit_before_stop_ticks=11.0 | best_exit_et=10:43 | exit_capture_pct=-418 | next_level=4H 09-28 18:00 low | next_level_ticks=12.0 | trade=2025-09-30 10:41 short | trigger_et=10:40 | limit_placed_et=10:40 | fill_et=10:41 | wait_mins=1.9 | C=0.43 | swing=6696.75 | S=11.25 | str_h1=0.4 | str_h2=0.43 | str_h3=0.47 | str_l1=0.5 | str_l2=1.0 | str_l3=0.4 | str_k1=1.0 | str_k2=-0.93 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=6711.25 | risk_usd=112.5 | target_r=4.0 | r_result=-1.05 | mfe_r=0.24 | mae_r=1.0 | giveback_r=1.27 | day_open_to_entry_pts=7.0 | pre60_move_pts=8.75 | dist_from_day_high_pts=13.25 | dist_from_day_low_pts=5.75 | after60_move_pts=18.25 | target_hit_after_exit=False
- date=2025-08-06 | entry_et=09:44 | side=short | level= | kind= | entry=6333.25 | stop=6344.25 | target=6289.25 | risk_ticks=44.0 | target_ticks=176.0 | exit=stop | exit_et=09:55 | mins_in_trade=10.8 | qty=2 | pnl=-115.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=44.0 | mfe_ticks=17.0 | heat_before_1R_ticks=185.0 | clean_entry=False | max_fav_by_close_ticks=30.0 | close_vs_entry_ticks=-158.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-45.0 | better_entry_30m_ticks=71.0 | best_exit_before_stop_ticks=17.0 | best_exit_et=09:51 | exit_capture_pct=-265 | next_level=4H 08-05 22:00 low | next_level_ticks=7.0 | trade=2025-08-06 09:44 short | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:44 | wait_mins=4.5 | C=0.38 | swing=6330.75 | S=11.0 | str_h1=0.4 | str_h2=-0.35 | str_h3=0.15 | str_l1=0.5 | str_l2=1.0 | str_l3=0.22 | str_k1=1.0 | str_k2=-0.3 | str_k3=-0.23 | tp_level= | tp_index= | exit_price=6344.5 | risk_usd=110.0 | target_r=4.0 | r_result=-1.05 | mfe_r=0.39 | mae_r=1.0 | giveback_r=1.41 | day_open_to_entry_pts=1.75 | pre60_move_pts=6.5 | dist_from_day_high_pts=5.75 | dist_from_day_low_pts=6.0 | after60_move_pts=18.75 | target_hit_after_exit=False

## v7_guard_run8__own

25 trades, net $392, win 32%, PF 1.26, avg R 0.12

### by exit
```
          n  win%   net$  avg$  avgR     PF
exit                                       
flatten  10    60  814.0  81.4  0.89  10.34
stop     15    13 -423.0 -28.2 -0.40   0.70
```

### by hour
```
       n  win%    net$   avg$  avgR    PF
hour                                     
09     7    57  1183.0  169.0  1.45  4.20
10    13    31  -521.0  -40.1 -0.33  0.39
11     1     0  -104.0 -104.0 -1.03  0.00
13     3     0  -146.0  -48.6 -0.57  0.00
14     1     0   -20.0  -20.2 -0.20  0.00
```

### by side
```
        n  win%   net$  avg$  avgR    PF
side                                    
long   14    36   21.0   1.5  0.07  1.03
short  11    27  371.0  33.7  0.18  1.49
```

### by C_tercile
```
           n  win%   net$  avg$  avgR    PF
C_tercile                                  
low        9    22  120.0  13.4  0.14  1.25
mid        8    38  528.0  65.9  0.39  2.01
high       8    38 -256.0 -32.0 -0.18  0.48
```

### by with_day_move
```
                n  win%   net$  avg$  avgR   PF
with_day_move                                  
False           3     0 -146.0 -48.6 -0.57  0.0
True           22    36  538.0  24.4  0.21  1.4
```

### by wait_bin
```
           n  win%   net$   avg$  avgR    PF
wait_bin                                    
<=2m      11    36  160.0   14.6  0.23  1.27
2-5m       7    57  852.0  121.6  0.98  4.02
5-10m      4     0 -322.0  -80.4 -0.84  0.00
10-20m     1     0  -82.0  -81.5 -1.03  0.00
20-30m     2     0 -217.0 -108.5 -1.04  0.00
```

### by weekday
```
           n  win%   net$   avg$  avgR    PF
weekday                                     
Friday     3    67  139.0   46.3  0.54  6.50
Monday     2    50  376.0  187.8  1.72  5.47
Thursday   4    25 -222.0  -55.4 -0.34  0.38
Tuesday    8    12 -483.0  -60.3 -0.53  0.23
Wednesday  8    38  582.0   72.7  0.44  2.42
```

### lead-up medians, winners (8) vs losers (17)
```
                        winners  losers
day_open_to_entry_pts      8.38    5.00
pre60_move_pts             8.88    8.75
dist_from_day_high_pts     3.88   11.00
dist_from_day_low_pts      7.38   10.00
wait_mins                  1.65    4.30
C                          0.38    0.37
risk_usd                  90.62  101.25
target_r                   8.00    8.00
heat_before_1R_ticks       9.00   91.00
```

### best 5 trades
- date=2025-08-20 | entry_et=09:42 | side=short | level= | kind= | entry=6421.75 | stop=6430.25 | target=6353.75 | risk_ticks=34.0 | target_ticks=272.0 | exit=stop | exit_et=11:09 | mins_in_trade=86.5 | qty=3 | pnl=621.75 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=4.0 | mfe_ticks=236.0 | heat_before_1R_ticks=4.0 | clean_entry=True | max_fav_by_close_ticks=236.0 | close_vs_entry_ticks=-0.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=167.0 | better_entry_30m_ticks=4.0 | best_exit_before_stop_ticks=236.0 | best_exit_et=10:53 | exit_capture_pct=71 | next_level=4H 08-19 22:00 high | next_level_ticks=4.0 | trade=2025-08-20 09:42 short | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:42 | wait_mins=2.8 | C=0.37 | swing=6421.5 | S=8.5 | str_h1=-0.2 | str_h2=0.17 | str_h3=0.16 | str_l1=0.5 | str_l2=1.0 | str_l3=0.28 | str_k1=1.0 | str_k2=-0.31 | str_k3=-0.43 | tp_level= | tp_index= | exit_price=6380.0 | risk_usd=127.5 | target_r=8.0 | r_result=4.88 | mfe_r=6.94 | mae_r=0.12 | giveback_r=2.03 | day_open_to_entry_pts=6.25 | pre60_move_pts=4.5 | dist_from_day_high_pts=9.0 | dist_from_day_low_pts=6.25 | after60_move_pts=2.75 | target_hit_after_exit=False
- date=2025-09-22 | entry_et=09:35 | side=long | level= | kind= | entry=6709.0 | stop=6698.75 | target=6791.0 | risk_ticks=41.0 | target_ticks=328.0 | exit=flatten | exit_et=15:15 | mins_in_trade=339.0 | qty=2 | pnl=459.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=12.0 | mfe_ticks=188.0 | heat_before_1R_ticks=12.0 | clean_entry=False | max_fav_by_close_ticks=191.0 | close_vs_entry_ticks=182.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=185.0 | better_entry_30m_ticks=12.0 | best_exit_before_stop_ticks=191.0 | best_exit_et=15:15 | exit_capture_pct=97 | next_level=4H 09-21 18:00 low | next_level_ticks=6.0 | trade=2025-09-22 09:35 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:35 | wait_mins=1.0 | C=0.33 | swing=6708.5 | S=10.25 | str_h1=-0.2 | str_h2=-0.71 | str_h3=0.08 | str_l1=0.5 | str_l2=1.0 | str_l3=0.53 | str_k1=1.0 | str_k2=-0.15 | str_k3=-0.4 | tp_level= | tp_index= | exit_price=6755.25 | risk_usd=102.5 | target_r=8.0 | r_result=4.48 | mfe_r=4.59 | mae_r=0.29 | giveback_r=0.07 | day_open_to_entry_pts=3.0 | pre60_move_pts=10.5 | dist_from_day_high_pts=3.0 | dist_from_day_low_pts=3.25 | after60_move_pts=1.5 | target_hit_after_exit=
- date=2025-09-24 | entry_et=09:43 | side=short | level= | kind= | entry=6720.5 | stop=6729.25 | target=6650.5 | risk_ticks=35.0 | target_ticks=280.0 | exit=stop | exit_et=13:10 | mins_in_trade=206.8 | qty=3 | pnl=366.75 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=1.0 | mfe_ticks=170.0 | heat_before_1R_ticks=1.0 | clean_entry=True | max_fav_by_close_ticks=170.0 | close_vs_entry_ticks=108.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=99.0 | better_entry_30m_ticks=1.0 | best_exit_before_stop_ticks=170.0 | best_exit_et=12:12 | exit_capture_pct=58 | next_level=4H 09-23 14:00 high | next_level_ticks=7.0 | trade=2025-09-24 09:43 short | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:43 | wait_mins=3.4 | C=0.37 | swing=6721.5 | S=8.75 | str_h1=0.6 | str_h2=-0.42 | str_h3=0.1 | str_l1=0.5 | str_l2=1.0 | str_l3=0.13 | str_k1=1.0 | str_k2=-0.21 | str_k3=-0.36 | tp_level= | tp_index= | exit_price=6695.75 | risk_usd=131.25 | target_r=8.0 | r_result=2.79 | mfe_r=4.86 | mae_r=0.03 | giveback_r=2.03 | day_open_to_entry_pts=6.75 | pre60_move_pts=7.25 | dist_from_day_high_pts=8.0 | dist_from_day_low_pts=3.25 | after60_move_pts=13.25 | target_hit_after_exit=False
- date=2025-10-07 | entry_et=10:32 | side=short | level= | kind= | entry=6786.5 | stop=6803.25 | target=6652.5 | risk_ticks=67.0 | target_ticks=536.0 | exit=flatten | exit_et=15:15 | mins_in_trade=282.7 | qty=1 | pnl=142.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=9.0 | mfe_ticks=157.0 | heat_before_1R_ticks=9.0 | clean_entry=False | max_fav_by_close_ticks=157.0 | close_vs_entry_ticks=91.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=115.0 | better_entry_30m_ticks=9.0 | best_exit_before_stop_ticks=157.0 | best_exit_et=11:51 | exit_capture_pct=73 | next_level=4H 10-07 06:00 low | next_level_ticks=9.0 | trade=2025-10-07 10:32 short | trigger_et=10:30 | limit_placed_et=10:30 | fill_et=10:32 | wait_mins=2.3 | C=0.32 | swing=6784.75 | S=16.75 | str_h1=-0.6 | str_h2=-0.56 | str_h3=0.15 | str_l1=0.5 | str_l2=1.0 | str_l3=0.55 | str_k1=1.0 | str_k2=-0.3 | str_k3=-0.36 | tp_level= | tp_index= | exit_price=6757.75 | risk_usd=83.75 | target_r=8.0 | r_result=1.7 | mfe_r=2.34 | mae_r=0.13 | giveback_r=0.63 | day_open_to_entry_pts=10.75 | pre60_move_pts=11.25 | dist_from_day_high_pts=15.25 | dist_from_day_low_pts=2.75 | after60_move_pts=2.0 | target_hit_after_exit=
- date=2025-09-04 | entry_et=10:40 | side=long | level= | kind= | entry=6476.0 | stop=6460.75 | target=6598.0 | risk_ticks=61.0 | target_ticks=488.0 | exit=flatten | exit_et=15:15 | mins_in_trade=274.8 | qty=1 | pnl=133.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=9.0 | mfe_ticks=113.0 | heat_before_1R_ticks=9.0 | clean_entry=False | max_fav_by_close_ticks=133.0 | close_vs_entry_ticks=129.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=108.0 | better_entry_30m_ticks=9.0 | best_exit_before_stop_ticks=133.0 | best_exit_et=15:54 | exit_capture_pct=81 | next_level= | next_level_ticks= | trade=2025-09-04 10:40 long | trigger_et=10:40 | limit_placed_et=10:40 | fill_et=10:40 | wait_mins=0.2 | C=0.5 | swing=6474.75 | S=15.25 | str_h1=1.0 | str_h2=0.38 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.55 | str_k1=1.0 | str_k2=-0.86 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=6503.0 | risk_usd=76.25 | target_r=8.0 | r_result=1.75 | mfe_r=1.85 | mae_r=0.15 | giveback_r=0.08 | day_open_to_entry_pts=10.25 | pre60_move_pts=5.25 | dist_from_day_high_pts=3.25 | dist_from_day_low_pts=19.75 | after60_move_pts=9.75 | target_hit_after_exit=

### worst 5 trades
- date=2025-08-19 | entry_et=09:37 | side=short | level= | kind= | entry=6461.25 | stop=6469.25 | target=6397.25 | risk_ticks=32.0 | target_ticks=256.0 | exit=stop | exit_et=09:42 | mins_in_trade=4.4 | qty=3 | pnl=-128.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=32.0 | mfe_ticks=6.0 | heat_before_1R_ticks=60.0 | clean_entry=False | max_fav_by_close_ticks=168.0 | close_vs_entry_ticks=155.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-33.0 | better_entry_30m_ticks=60.0 | best_exit_before_stop_ticks=6.0 | best_exit_et=09:38 | exit_capture_pct=-550 | next_level=4H 08-18 14:00 low | next_level_ticks=5.0 | trade=2025-08-19 09:37 short | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:37 | wait_mins=2.8 | C=0.46 | swing=6459.5 | S=8.0 | str_h1=0.2 | str_h2=0.28 | str_h3=0.4 | str_l1=0.5 | str_l2=1.0 | str_l3=0.62 | str_k1=1.0 | str_k2=-0.81 | str_k3=-0.44 | tp_level= | tp_index= | exit_price=6469.5 | risk_usd=120.0 | target_r=8.0 | r_result=-1.07 | mfe_r=0.19 | mae_r=1.0 | giveback_r=1.22 | day_open_to_entry_pts=5.0 | pre60_move_pts=10.75 | dist_from_day_high_pts=6.5 | dist_from_day_low_pts=6.5 | after60_move_pts=11.25 | target_hit_after_exit=False
- date=2025-08-21 | entry_et=10:25 | side=long | level= | kind= | entry=6408.0 | stop=6383.25 | target=6606.0 | risk_ticks=99.0 | target_ticks=792.0 | exit=stop | exit_et=12:01 | mins_in_trade=95.6 | qty=1 | pnl=-126.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=99.0 | mfe_ticks=17.0 | heat_before_1R_ticks=151.0 | clean_entry=False | max_fav_by_close_ticks=17.0 | close_vs_entry_ticks=-76.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-100.0 | better_entry_30m_ticks=59.0 | best_exit_before_stop_ticks=17.0 | best_exit_et=10:29 | exit_capture_pct=-588 | next_level=4H 08-19 22:00 low | next_level_ticks=4.0 | trade=2025-08-21 10:25 long | trigger_et=10:25 | limit_placed_et=10:25 | fill_et=10:25 | wait_mins=0.7 | C=0.37 | swing=6408.25 | S=24.75 | str_h1=0.6 | str_h2=-0.54 | str_h3=0.22 | str_l1=0.5 | str_l2=1.0 | str_l3=0.33 | str_k1=1.0 | str_k2=-0.55 | str_k3=-0.46 | tp_level= | tp_index= | exit_price=6383.0 | risk_usd=123.75 | target_r=8.0 | r_result=-1.02 | mfe_r=0.17 | mae_r=1.0 | giveback_r=1.18 | day_open_to_entry_pts=12.75 | pre60_move_pts=17.75 | dist_from_day_high_pts=2.5 | dist_from_day_low_pts=32.5 | after60_move_pts=9.75 | target_hit_after_exit=False
- date=2025-09-23 | entry_et=09:36 | side=long | level= | kind= | entry=6752.0 | stop=6747.5 | target=6788.0 | risk_ticks=18.0 | target_ticks=144.0 | exit=stop | exit_et=10:03 | mins_in_trade=26.9 | qty=5 | pnl=-126.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=18.0 | mfe_ticks=18.0 | heat_before_1R_ticks=14.0 | clean_entry=False | max_fav_by_close_ticks=18.0 | close_vs_entry_ticks=-140.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-19.0 | better_entry_30m_ticks=18.0 | best_exit_before_stop_ticks=18.0 | best_exit_et=09:53 | exit_capture_pct=-106 | next_level=4H 09-22 18:00 high | next_level_ticks=5.0 | trade=2025-09-23 09:36 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:36 | wait_mins=1.9 | C=0.42 | swing=6752.75 | S=4.5 | str_h1=0.2 | str_h2=-0.06 | str_h3=0.38 | str_l1=0.5 | str_l2=1.0 | str_l3=0.52 | str_k1=1.0 | str_k2=-0.73 | str_k3=-0.4 | tp_level= | tp_index= | exit_price=6747.25 | risk_usd=112.5 | target_r=8.0 | r_result=-1.12 | mfe_r=1.0 | mae_r=1.0 | giveback_r=2.06 | day_open_to_entry_pts=1.75 | pre60_move_pts=3.25 | dist_from_day_high_pts=3.0 | dist_from_day_low_pts=3.0 | after60_move_pts=8.25 | target_hit_after_exit=False
- date=2025-09-30 | entry_et=10:41 | side=short | level= | kind= | entry=6699.75 | stop=6711.0 | target=6609.75 | risk_ticks=45.0 | target_ticks=360.0 | exit=stop | exit_et=10:55 | mins_in_trade=13.9 | qty=2 | pnl=-118.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=45.0 | mfe_ticks=11.0 | heat_before_1R_ticks=175.0 | clean_entry=False | max_fav_by_close_ticks=27.0 | close_vs_entry_ticks=-164.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-46.0 | better_entry_30m_ticks=56.0 | best_exit_before_stop_ticks=11.0 | best_exit_et=10:43 | exit_capture_pct=-418 | next_level=4H 09-28 18:00 low | next_level_ticks=12.0 | trade=2025-09-30 10:41 short | trigger_et=10:40 | limit_placed_et=10:40 | fill_et=10:41 | wait_mins=1.9 | C=0.43 | swing=6696.75 | S=11.25 | str_h1=0.4 | str_h2=0.43 | str_h3=0.47 | str_l1=0.5 | str_l2=1.0 | str_l3=0.4 | str_k1=1.0 | str_k2=-0.93 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=6711.25 | risk_usd=112.5 | target_r=8.0 | r_result=-1.05 | mfe_r=0.24 | mae_r=1.0 | giveback_r=1.27 | day_open_to_entry_pts=7.0 | pre60_move_pts=8.75 | dist_from_day_high_pts=13.25 | dist_from_day_low_pts=5.75 | after60_move_pts=18.25 | target_hit_after_exit=False
- date=2025-08-06 | entry_et=09:44 | side=short | level= | kind= | entry=6333.25 | stop=6344.25 | target=6245.25 | risk_ticks=44.0 | target_ticks=352.0 | exit=stop | exit_et=09:55 | mins_in_trade=10.8 | qty=2 | pnl=-115.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=44.0 | mfe_ticks=17.0 | heat_before_1R_ticks=185.0 | clean_entry=False | max_fav_by_close_ticks=30.0 | close_vs_entry_ticks=-158.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-45.0 | better_entry_30m_ticks=71.0 | best_exit_before_stop_ticks=17.0 | best_exit_et=09:51 | exit_capture_pct=-265 | next_level=4H 08-05 22:00 low | next_level_ticks=7.0 | trade=2025-08-06 09:44 short | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:44 | wait_mins=4.5 | C=0.38 | swing=6330.75 | S=11.0 | str_h1=0.4 | str_h2=-0.35 | str_h3=0.15 | str_l1=0.5 | str_l2=1.0 | str_l3=0.22 | str_k1=1.0 | str_k2=-0.3 | str_k3=-0.23 | tp_level= | tp_index= | exit_price=6344.5 | risk_usd=110.0 | target_r=8.0 | r_result=-1.05 | mfe_r=0.39 | mae_r=1.0 | giveback_r=1.41 | day_open_to_entry_pts=1.75 | pre60_move_pts=6.5 | dist_from_day_high_pts=5.75 | dist_from_day_low_pts=6.0 | after60_move_pts=18.75 | target_hit_after_exit=False

## v8_guard__own

25 trades, net $5, win 32%, PF 1.00, avg R 0.10

### by exit
```
          n  win%    net$   avg$  avgR    PF
exit                                        
flatten   9    56   355.0   39.4  0.49  5.07
stop     13     0 -1411.0 -108.6 -1.05  0.00
target    3   100  1061.0  353.7  3.86   inf
```

### by hour
```
       n  win%   net$   avg$  avgR    PF
hour                                    
09     7    57  796.0  113.7  1.37  3.15
10    13    31 -521.0  -40.1 -0.33  0.39
11     1     0 -104.0 -104.0 -1.03  0.00
13     3     0 -146.0  -48.6 -0.57  0.00
14     1     0  -20.0  -20.2 -0.20  0.00
```

### by side
```
        n  win%  net$  avg$  avgR    PF
side                                   
long   14    36 -43.0  -3.1  0.02  0.94
short  11    27  48.0   4.3  0.18  1.06
```

### by C_tercile
```
           n  win%   net$  avg$  avgR    PF
C_tercile                                  
low        9    22   57.0   6.3  0.07  1.12
mid        8    38  204.0  25.5  0.39  1.39
high       8    38 -256.0 -32.0 -0.18  0.48
```

### by with_day_move
```
                n  win%   net$  avg$  avgR    PF
with_day_move                                   
False           3     0 -146.0 -48.6 -0.57  0.00
True           22    36  150.0   6.8  0.19  1.11
```

### by wait_bin
```
           n  win%   net$   avg$  avgR    PF
wait_bin                                    
<=2m      11    36   96.0    8.8  0.18  1.16
2-5m       7    57  528.0   75.5  0.99  2.88
5-10m      4     0 -322.0  -80.4 -0.84  0.00
10-20m     1     0  -82.0  -81.5 -1.03  0.00
20-30m     2     0 -217.0 -108.5 -1.04  0.00
```

### by weekday
```
           n  win%   net$   avg$  avgR    PF
weekday                                     
Friday     3    67  139.0   46.3  0.54  6.50
Monday     2    50  312.0  155.9  1.41  4.71
Thursday   4    25 -222.0  -55.4 -0.34  0.38
Tuesday    8    12 -483.0  -60.3 -0.53  0.23
Wednesday  8    38  258.0   32.3  0.44  1.63
```

### lead-up medians, winners (8) vs losers (17)
```
                        winners  losers
day_open_to_entry_pts      8.38    5.00
pre60_move_pts             8.88    8.75
dist_from_day_high_pts     3.88   11.00
dist_from_day_low_pts      7.38   10.00
wait_mins                  1.65    4.30
C                          0.38    0.37
risk_usd                  85.62  101.25
target_r                   4.00    4.00
heat_before_1R_ticks       9.00   91.00
```

### best 5 trades
- date=2025-09-22 | entry_et=09:35 | side=long | level= | kind= | entry=6709.0 | stop=6698.75 | target=6750.0 | risk_ticks=41.0 | target_ticks=164.0 | exit=target | exit_et=13:31 | mins_in_trade=235.4 | qty=2 | pnl=395.75 | partial_qty=1 | partial_pnl=192.25 | mae_ticks=12.0 | mfe_ticks=165.0 | heat_before_1R_ticks=12.0 | clean_entry=False | max_fav_by_close_ticks=191.0 | close_vs_entry_ticks=182.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=159.5 | better_entry_30m_ticks=12.0 | best_exit_before_stop_ticks=191.0 | best_exit_et=15:15 | exit_capture_pct=84 | next_level=4H 09-21 18:00 low | next_level_ticks=6.0 | trade=2025-09-22 09:35 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:35 | wait_mins=1.0 | C=0.33 | swing=6708.5 | S=10.25 | str_h1=-0.2 | str_h2=-0.71 | str_h3=0.08 | str_l1=0.5 | str_l2=1.0 | str_l3=0.53 | str_k1=1.0 | str_k2=-0.15 | str_k3=-0.4 | tp_level= | tp_index= | exit_price=6750.0 | risk_usd=102.5 | target_r=4.0 | r_result=3.86 | mfe_r=4.02 | mae_r=0.29 | giveback_r=0.13 | day_open_to_entry_pts=3.0 | pre60_move_pts=10.5 | dist_from_day_high_pts=3.0 | dist_from_day_low_pts=3.25 | after60_move_pts=2.0 | target_hit_after_exit=
- date=2025-09-24 | entry_et=09:43 | side=short | level= | kind= | entry=6720.5 | stop=6729.25 | target=6685.5 | risk_ticks=35.0 | target_ticks=140.0 | exit=target | exit_et=11:58 | mins_in_trade=135.0 | qty=2 | pnl=337.0 | partial_qty=1 | partial_pnl=163.5 | mae_ticks=1.0 | mfe_ticks=141.0 | heat_before_1R_ticks=1.0 | clean_entry=True | max_fav_by_close_ticks=170.0 | close_vs_entry_ticks=108.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=136.0 | better_entry_30m_ticks=1.0 | best_exit_before_stop_ticks=170.0 | best_exit_et=12:12 | exit_capture_pct=80 | next_level=4H 09-23 14:00 high | next_level_ticks=7.0 | trade=2025-09-24 09:43 short | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:43 | wait_mins=3.4 | C=0.37 | swing=6721.5 | S=8.75 | str_h1=0.6 | str_h2=-0.42 | str_h3=0.1 | str_l1=0.5 | str_l2=1.0 | str_l3=0.13 | str_k1=1.0 | str_k2=-0.21 | str_k3=-0.36 | tp_level= | tp_index= | exit_price=6685.5 | risk_usd=87.5 | target_r=4.0 | r_result=3.85 | mfe_r=4.03 | mae_r=0.03 | giveback_r=0.14 | day_open_to_entry_pts=6.75 | pre60_move_pts=7.25 | dist_from_day_high_pts=8.0 | dist_from_day_low_pts=3.25 | after60_move_pts=7.5 | target_hit_after_exit=
- date=2025-08-20 | entry_et=09:42 | side=short | level= | kind= | entry=6421.75 | stop=6430.25 | target=6387.75 | risk_ticks=34.0 | target_ticks=136.0 | exit=target | exit_et=09:56 | mins_in_trade=13.4 | qty=2 | pnl=328.25 | partial_qty=1 | partial_pnl=159.75 | mae_ticks=4.0 | mfe_ticks=139.0 | heat_before_1R_ticks=4.0 | clean_entry=True | max_fav_by_close_ticks=236.0 | close_vs_entry_ticks=-0.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=132.5 | better_entry_30m_ticks=4.0 | best_exit_before_stop_ticks=236.0 | best_exit_et=10:53 | exit_capture_pct=56 | next_level=4H 08-19 22:00 high | next_level_ticks=4.0 | trade=2025-08-20 09:42 short | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:42 | wait_mins=2.8 | C=0.37 | swing=6421.5 | S=8.5 | str_h1=-0.2 | str_h2=0.17 | str_h3=0.16 | str_l1=0.5 | str_l2=1.0 | str_l3=0.28 | str_k1=1.0 | str_k2=-0.31 | str_k3=-0.43 | tp_level= | tp_index= | exit_price=6387.75 | risk_usd=85.0 | target_r=4.0 | r_result=3.86 | mfe_r=4.09 | mae_r=0.12 | giveback_r=0.19 | day_open_to_entry_pts=6.25 | pre60_move_pts=4.5 | dist_from_day_high_pts=9.0 | dist_from_day_low_pts=6.25 | after60_move_pts=25.0 | target_hit_after_exit=
- date=2025-10-07 | entry_et=10:32 | side=short | level= | kind= | entry=6786.5 | stop=6803.25 | target=6719.5 | risk_ticks=67.0 | target_ticks=268.0 | exit=flatten | exit_et=15:15 | mins_in_trade=282.7 | qty=1 | pnl=142.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=9.0 | mfe_ticks=157.0 | heat_before_1R_ticks=9.0 | clean_entry=False | max_fav_by_close_ticks=157.0 | close_vs_entry_ticks=91.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=115.0 | better_entry_30m_ticks=9.0 | best_exit_before_stop_ticks=157.0 | best_exit_et=11:51 | exit_capture_pct=73 | next_level=4H 10-07 06:00 low | next_level_ticks=9.0 | trade=2025-10-07 10:32 short | trigger_et=10:30 | limit_placed_et=10:30 | fill_et=10:32 | wait_mins=2.3 | C=0.32 | swing=6784.75 | S=16.75 | str_h1=-0.6 | str_h2=-0.56 | str_h3=0.15 | str_l1=0.5 | str_l2=1.0 | str_l3=0.55 | str_k1=1.0 | str_k2=-0.3 | str_k3=-0.36 | tp_level= | tp_index= | exit_price=6757.75 | risk_usd=83.75 | target_r=4.0 | r_result=1.7 | mfe_r=2.34 | mae_r=0.13 | giveback_r=0.63 | day_open_to_entry_pts=10.75 | pre60_move_pts=11.25 | dist_from_day_high_pts=15.25 | dist_from_day_low_pts=2.75 | after60_move_pts=2.0 | target_hit_after_exit=
- date=2025-09-04 | entry_et=10:40 | side=long | level= | kind= | entry=6476.0 | stop=6460.75 | target=6537.0 | risk_ticks=61.0 | target_ticks=244.0 | exit=flatten | exit_et=15:15 | mins_in_trade=274.8 | qty=1 | pnl=133.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=9.0 | mfe_ticks=113.0 | heat_before_1R_ticks=9.0 | clean_entry=False | max_fav_by_close_ticks=133.0 | close_vs_entry_ticks=129.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=108.0 | better_entry_30m_ticks=9.0 | best_exit_before_stop_ticks=133.0 | best_exit_et=15:54 | exit_capture_pct=81 | next_level= | next_level_ticks= | trade=2025-09-04 10:40 long | trigger_et=10:40 | limit_placed_et=10:40 | fill_et=10:40 | wait_mins=0.2 | C=0.5 | swing=6474.75 | S=15.25 | str_h1=1.0 | str_h2=0.38 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.55 | str_k1=1.0 | str_k2=-0.86 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=6503.0 | risk_usd=76.25 | target_r=4.0 | r_result=1.75 | mfe_r=1.85 | mae_r=0.15 | giveback_r=0.08 | day_open_to_entry_pts=10.25 | pre60_move_pts=5.25 | dist_from_day_high_pts=3.25 | dist_from_day_low_pts=19.75 | after60_move_pts=9.75 | target_hit_after_exit=

### worst 5 trades
- date=2025-08-19 | entry_et=09:37 | side=short | level= | kind= | entry=6461.25 | stop=6469.25 | target=6429.25 | risk_ticks=32.0 | target_ticks=128.0 | exit=stop | exit_et=09:42 | mins_in_trade=4.4 | qty=3 | pnl=-128.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=32.0 | mfe_ticks=6.0 | heat_before_1R_ticks=60.0 | clean_entry=False | max_fav_by_close_ticks=168.0 | close_vs_entry_ticks=155.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=True | with_day_move=True | exit_ticks=-33.0 | better_entry_30m_ticks=60.0 | best_exit_before_stop_ticks=6.0 | best_exit_et=09:38 | exit_capture_pct=-550 | next_level=4H 08-18 14:00 low | next_level_ticks=5.0 | trade=2025-08-19 09:37 short | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:37 | wait_mins=2.8 | C=0.46 | swing=6459.5 | S=8.0 | str_h1=0.2 | str_h2=0.28 | str_h3=0.4 | str_l1=0.5 | str_l2=1.0 | str_l3=0.62 | str_k1=1.0 | str_k2=-0.81 | str_k3=-0.44 | tp_level= | tp_index= | exit_price=6469.5 | risk_usd=120.0 | target_r=4.0 | r_result=-1.07 | mfe_r=0.19 | mae_r=1.0 | giveback_r=1.22 | day_open_to_entry_pts=5.0 | pre60_move_pts=10.75 | dist_from_day_high_pts=6.5 | dist_from_day_low_pts=6.5 | after60_move_pts=11.25 | target_hit_after_exit=True
- date=2025-08-21 | entry_et=10:25 | side=long | level= | kind= | entry=6408.0 | stop=6383.25 | target=6507.0 | risk_ticks=99.0 | target_ticks=396.0 | exit=stop | exit_et=12:01 | mins_in_trade=95.6 | qty=1 | pnl=-126.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=99.0 | mfe_ticks=17.0 | heat_before_1R_ticks=151.0 | clean_entry=False | max_fav_by_close_ticks=17.0 | close_vs_entry_ticks=-76.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-100.0 | better_entry_30m_ticks=59.0 | best_exit_before_stop_ticks=17.0 | best_exit_et=10:29 | exit_capture_pct=-588 | next_level=4H 08-19 22:00 low | next_level_ticks=4.0 | trade=2025-08-21 10:25 long | trigger_et=10:25 | limit_placed_et=10:25 | fill_et=10:25 | wait_mins=0.7 | C=0.37 | swing=6408.25 | S=24.75 | str_h1=0.6 | str_h2=-0.54 | str_h3=0.22 | str_l1=0.5 | str_l2=1.0 | str_l3=0.33 | str_k1=1.0 | str_k2=-0.55 | str_k3=-0.46 | tp_level= | tp_index= | exit_price=6383.0 | risk_usd=123.75 | target_r=4.0 | r_result=-1.02 | mfe_r=0.17 | mae_r=1.0 | giveback_r=1.18 | day_open_to_entry_pts=12.75 | pre60_move_pts=17.75 | dist_from_day_high_pts=2.5 | dist_from_day_low_pts=32.5 | after60_move_pts=9.75 | target_hit_after_exit=False
- date=2025-09-23 | entry_et=09:36 | side=long | level= | kind= | entry=6752.0 | stop=6747.5 | target=6770.0 | risk_ticks=18.0 | target_ticks=72.0 | exit=stop | exit_et=10:03 | mins_in_trade=26.9 | qty=5 | pnl=-126.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=18.0 | mfe_ticks=18.0 | heat_before_1R_ticks=14.0 | clean_entry=False | max_fav_by_close_ticks=18.0 | close_vs_entry_ticks=-140.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-19.0 | better_entry_30m_ticks=18.0 | best_exit_before_stop_ticks=18.0 | best_exit_et=09:53 | exit_capture_pct=-106 | next_level=4H 09-22 18:00 high | next_level_ticks=5.0 | trade=2025-09-23 09:36 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:36 | wait_mins=1.9 | C=0.42 | swing=6752.75 | S=4.5 | str_h1=0.2 | str_h2=-0.06 | str_h3=0.38 | str_l1=0.5 | str_l2=1.0 | str_l3=0.52 | str_k1=1.0 | str_k2=-0.73 | str_k3=-0.4 | tp_level= | tp_index= | exit_price=6747.25 | risk_usd=112.5 | target_r=4.0 | r_result=-1.12 | mfe_r=1.0 | mae_r=1.0 | giveback_r=2.06 | day_open_to_entry_pts=1.75 | pre60_move_pts=3.25 | dist_from_day_high_pts=3.0 | dist_from_day_low_pts=3.0 | after60_move_pts=8.25 | target_hit_after_exit=False
- date=2025-09-30 | entry_et=10:41 | side=short | level= | kind= | entry=6699.75 | stop=6711.0 | target=6654.75 | risk_ticks=45.0 | target_ticks=180.0 | exit=stop | exit_et=10:55 | mins_in_trade=13.9 | qty=2 | pnl=-118.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=45.0 | mfe_ticks=11.0 | heat_before_1R_ticks=175.0 | clean_entry=False | max_fav_by_close_ticks=27.0 | close_vs_entry_ticks=-164.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-46.0 | better_entry_30m_ticks=56.0 | best_exit_before_stop_ticks=11.0 | best_exit_et=10:43 | exit_capture_pct=-418 | next_level=4H 09-28 18:00 low | next_level_ticks=12.0 | trade=2025-09-30 10:41 short | trigger_et=10:40 | limit_placed_et=10:40 | fill_et=10:41 | wait_mins=1.9 | C=0.43 | swing=6696.75 | S=11.25 | str_h1=0.4 | str_h2=0.43 | str_h3=0.47 | str_l1=0.5 | str_l2=1.0 | str_l3=0.4 | str_k1=1.0 | str_k2=-0.93 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=6711.25 | risk_usd=112.5 | target_r=4.0 | r_result=-1.05 | mfe_r=0.24 | mae_r=1.0 | giveback_r=1.27 | day_open_to_entry_pts=7.0 | pre60_move_pts=8.75 | dist_from_day_high_pts=13.25 | dist_from_day_low_pts=5.75 | after60_move_pts=18.25 | target_hit_after_exit=False
- date=2025-08-06 | entry_et=09:44 | side=short | level= | kind= | entry=6333.25 | stop=6344.25 | target=6289.25 | risk_ticks=44.0 | target_ticks=176.0 | exit=stop | exit_et=09:55 | mins_in_trade=10.8 | qty=2 | pnl=-115.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=44.0 | mfe_ticks=17.0 | heat_before_1R_ticks=185.0 | clean_entry=False | max_fav_by_close_ticks=30.0 | close_vs_entry_ticks=-158.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-45.0 | better_entry_30m_ticks=71.0 | best_exit_before_stop_ticks=17.0 | best_exit_et=09:51 | exit_capture_pct=-265 | next_level=4H 08-05 22:00 low | next_level_ticks=7.0 | trade=2025-08-06 09:44 short | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:44 | wait_mins=4.5 | C=0.38 | swing=6330.75 | S=11.0 | str_h1=0.4 | str_h2=-0.35 | str_h3=0.15 | str_l1=0.5 | str_l2=1.0 | str_l3=0.22 | str_k1=1.0 | str_k2=-0.3 | str_k3=-0.23 | tp_level= | tp_index= | exit_price=6344.5 | risk_usd=110.0 | target_r=4.0 | r_result=-1.05 | mfe_r=0.39 | mae_r=1.0 | giveback_r=1.41 | day_open_to_entry_pts=1.75 | pre60_move_pts=6.5 | dist_from_day_high_pts=5.75 | dist_from_day_low_pts=6.0 | after60_move_pts=18.75 | target_hit_after_exit=False

## v8_guard_run8__own

25 trades, net $62, win 32%, PF 1.04, avg R 0.12

### by exit
```
          n  win%   net$  avg$  avgR     PF
exit                                       
flatten  10    60  814.0  81.4  0.89  10.34
stop     15    13 -752.0 -50.2 -0.40   0.47
```

### by hour
```
       n  win%   net$   avg$  avgR    PF
hour                                    
09     7    57  853.0  121.9  1.45  3.31
10    13    31 -521.0  -40.1 -0.33  0.39
11     1     0 -104.0 -104.0 -1.03  0.00
13     3     0 -146.0  -48.6 -0.57  0.00
14     1     0  -20.0  -20.2 -0.20  0.00
```

### by side
```
        n  win%  net$  avg$  avgR    PF
side                                   
long   14    36  21.0   1.5  0.07  1.03
short  11    27  42.0   3.8  0.18  1.05
```

### by C_tercile
```
           n  win%   net$  avg$  avgR    PF
C_tercile                                  
low        9    22  120.0  13.4  0.14  1.25
mid        8    38  198.0  24.8  0.39  1.38
high       8    38 -256.0 -32.0 -0.18  0.48
```

### by with_day_move
```
                n  win%   net$  avg$  avgR    PF
with_day_move                                   
False           3     0 -146.0 -48.6 -0.57  0.00
True           22    36  208.0   9.5  0.21  1.15
```

### by wait_bin
```
           n  win%   net$   avg$  avgR    PF
wait_bin                                    
<=2m      11    36  160.0   14.6  0.23  1.27
2-5m       7    57  522.0   74.6  0.98  2.85
5-10m      4     0 -322.0  -80.4 -0.84  0.00
10-20m     1     0  -82.0  -81.5 -1.03  0.00
20-30m     2     0 -217.0 -108.5 -1.04  0.00
```

### by weekday
```
           n  win%   net$   avg$  avgR    PF
weekday                                     
Friday     3    67  139.0   46.3  0.54  6.50
Monday     2    50  376.0  187.8  1.72  5.47
Thursday   4    25 -222.0  -55.4 -0.34  0.38
Tuesday    8    12 -483.0  -60.3 -0.53  0.23
Wednesday  8    38  252.0   31.5  0.44  1.62
```

### lead-up medians, winners (8) vs losers (17)
```
                        winners  losers
day_open_to_entry_pts      8.38    5.00
pre60_move_pts             8.88    8.75
dist_from_day_high_pts     3.88   11.00
dist_from_day_low_pts      7.38   10.00
wait_mins                  1.65    4.30
C                          0.38    0.37
risk_usd                  85.62  101.25
target_r                   8.00    8.00
heat_before_1R_ticks       9.00   91.00
```

### best 5 trades
- date=2025-09-22 | entry_et=09:35 | side=long | level= | kind= | entry=6709.0 | stop=6698.75 | target=6791.0 | risk_ticks=41.0 | target_ticks=328.0 | exit=flatten | exit_et=15:15 | mins_in_trade=339.0 | qty=2 | pnl=459.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=12.0 | mfe_ticks=188.0 | heat_before_1R_ticks=12.0 | clean_entry=False | max_fav_by_close_ticks=191.0 | close_vs_entry_ticks=182.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=185.0 | better_entry_30m_ticks=12.0 | best_exit_before_stop_ticks=191.0 | best_exit_et=15:15 | exit_capture_pct=97 | next_level=4H 09-21 18:00 low | next_level_ticks=6.0 | trade=2025-09-22 09:35 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:35 | wait_mins=1.0 | C=0.33 | swing=6708.5 | S=10.25 | str_h1=-0.2 | str_h2=-0.71 | str_h3=0.08 | str_l1=0.5 | str_l2=1.0 | str_l3=0.53 | str_k1=1.0 | str_k2=-0.15 | str_k3=-0.4 | tp_level= | tp_index= | exit_price=6755.25 | risk_usd=102.5 | target_r=8.0 | r_result=4.48 | mfe_r=4.59 | mae_r=0.29 | giveback_r=0.07 | day_open_to_entry_pts=3.0 | pre60_move_pts=10.5 | dist_from_day_high_pts=3.0 | dist_from_day_low_pts=3.25 | after60_move_pts=1.5 | target_hit_after_exit=
- date=2025-08-20 | entry_et=09:42 | side=short | level= | kind= | entry=6421.75 | stop=6430.25 | target=6353.75 | risk_ticks=34.0 | target_ticks=272.0 | exit=stop | exit_et=11:09 | mins_in_trade=86.5 | qty=2 | pnl=414.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=4.0 | mfe_ticks=236.0 | heat_before_1R_ticks=4.0 | clean_entry=True | max_fav_by_close_ticks=236.0 | close_vs_entry_ticks=-0.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=167.0 | better_entry_30m_ticks=4.0 | best_exit_before_stop_ticks=236.0 | best_exit_et=10:53 | exit_capture_pct=71 | next_level=4H 08-19 22:00 high | next_level_ticks=4.0 | trade=2025-08-20 09:42 short | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:42 | wait_mins=2.8 | C=0.37 | swing=6421.5 | S=8.5 | str_h1=-0.2 | str_h2=0.17 | str_h3=0.16 | str_l1=0.5 | str_l2=1.0 | str_l3=0.28 | str_k1=1.0 | str_k2=-0.31 | str_k3=-0.43 | tp_level= | tp_index= | exit_price=6380.0 | risk_usd=85.0 | target_r=8.0 | r_result=4.88 | mfe_r=6.94 | mae_r=0.12 | giveback_r=2.03 | day_open_to_entry_pts=6.25 | pre60_move_pts=4.5 | dist_from_day_high_pts=9.0 | dist_from_day_low_pts=6.25 | after60_move_pts=2.75 | target_hit_after_exit=False
- date=2025-09-24 | entry_et=09:43 | side=short | level= | kind= | entry=6720.5 | stop=6729.25 | target=6650.5 | risk_ticks=35.0 | target_ticks=280.0 | exit=stop | exit_et=13:10 | mins_in_trade=206.8 | qty=2 | pnl=244.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=1.0 | mfe_ticks=170.0 | heat_before_1R_ticks=1.0 | clean_entry=True | max_fav_by_close_ticks=170.0 | close_vs_entry_ticks=108.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=99.0 | better_entry_30m_ticks=1.0 | best_exit_before_stop_ticks=170.0 | best_exit_et=12:12 | exit_capture_pct=58 | next_level=4H 09-23 14:00 high | next_level_ticks=7.0 | trade=2025-09-24 09:43 short | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:43 | wait_mins=3.4 | C=0.37 | swing=6721.5 | S=8.75 | str_h1=0.6 | str_h2=-0.42 | str_h3=0.1 | str_l1=0.5 | str_l2=1.0 | str_l3=0.13 | str_k1=1.0 | str_k2=-0.21 | str_k3=-0.36 | tp_level= | tp_index= | exit_price=6695.75 | risk_usd=87.5 | target_r=8.0 | r_result=2.79 | mfe_r=4.86 | mae_r=0.03 | giveback_r=2.03 | day_open_to_entry_pts=6.75 | pre60_move_pts=7.25 | dist_from_day_high_pts=8.0 | dist_from_day_low_pts=3.25 | after60_move_pts=13.25 | target_hit_after_exit=False
- date=2025-10-07 | entry_et=10:32 | side=short | level= | kind= | entry=6786.5 | stop=6803.25 | target=6652.5 | risk_ticks=67.0 | target_ticks=536.0 | exit=flatten | exit_et=15:15 | mins_in_trade=282.7 | qty=1 | pnl=142.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=9.0 | mfe_ticks=157.0 | heat_before_1R_ticks=9.0 | clean_entry=False | max_fav_by_close_ticks=157.0 | close_vs_entry_ticks=91.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=115.0 | better_entry_30m_ticks=9.0 | best_exit_before_stop_ticks=157.0 | best_exit_et=11:51 | exit_capture_pct=73 | next_level=4H 10-07 06:00 low | next_level_ticks=9.0 | trade=2025-10-07 10:32 short | trigger_et=10:30 | limit_placed_et=10:30 | fill_et=10:32 | wait_mins=2.3 | C=0.32 | swing=6784.75 | S=16.75 | str_h1=-0.6 | str_h2=-0.56 | str_h3=0.15 | str_l1=0.5 | str_l2=1.0 | str_l3=0.55 | str_k1=1.0 | str_k2=-0.3 | str_k3=-0.36 | tp_level= | tp_index= | exit_price=6757.75 | risk_usd=83.75 | target_r=8.0 | r_result=1.7 | mfe_r=2.34 | mae_r=0.13 | giveback_r=0.63 | day_open_to_entry_pts=10.75 | pre60_move_pts=11.25 | dist_from_day_high_pts=15.25 | dist_from_day_low_pts=2.75 | after60_move_pts=2.0 | target_hit_after_exit=
- date=2025-09-04 | entry_et=10:40 | side=long | level= | kind= | entry=6476.0 | stop=6460.75 | target=6598.0 | risk_ticks=61.0 | target_ticks=488.0 | exit=flatten | exit_et=15:15 | mins_in_trade=274.8 | qty=1 | pnl=133.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=9.0 | mfe_ticks=113.0 | heat_before_1R_ticks=9.0 | clean_entry=False | max_fav_by_close_ticks=133.0 | close_vs_entry_ticks=129.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=108.0 | better_entry_30m_ticks=9.0 | best_exit_before_stop_ticks=133.0 | best_exit_et=15:54 | exit_capture_pct=81 | next_level= | next_level_ticks= | trade=2025-09-04 10:40 long | trigger_et=10:40 | limit_placed_et=10:40 | fill_et=10:40 | wait_mins=0.2 | C=0.5 | swing=6474.75 | S=15.25 | str_h1=1.0 | str_h2=0.38 | str_h3=0.5 | str_l1=0.5 | str_l2=1.0 | str_l3=0.55 | str_k1=1.0 | str_k2=-0.86 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=6503.0 | risk_usd=76.25 | target_r=8.0 | r_result=1.75 | mfe_r=1.85 | mae_r=0.15 | giveback_r=0.08 | day_open_to_entry_pts=10.25 | pre60_move_pts=5.25 | dist_from_day_high_pts=3.25 | dist_from_day_low_pts=19.75 | after60_move_pts=9.75 | target_hit_after_exit=

### worst 5 trades
- date=2025-08-19 | entry_et=09:37 | side=short | level= | kind= | entry=6461.25 | stop=6469.25 | target=6397.25 | risk_ticks=32.0 | target_ticks=256.0 | exit=stop | exit_et=09:42 | mins_in_trade=4.4 | qty=3 | pnl=-128.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=32.0 | mfe_ticks=6.0 | heat_before_1R_ticks=60.0 | clean_entry=False | max_fav_by_close_ticks=168.0 | close_vs_entry_ticks=155.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-33.0 | better_entry_30m_ticks=60.0 | best_exit_before_stop_ticks=6.0 | best_exit_et=09:38 | exit_capture_pct=-550 | next_level=4H 08-18 14:00 low | next_level_ticks=5.0 | trade=2025-08-19 09:37 short | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:37 | wait_mins=2.8 | C=0.46 | swing=6459.5 | S=8.0 | str_h1=0.2 | str_h2=0.28 | str_h3=0.4 | str_l1=0.5 | str_l2=1.0 | str_l3=0.62 | str_k1=1.0 | str_k2=-0.81 | str_k3=-0.44 | tp_level= | tp_index= | exit_price=6469.5 | risk_usd=120.0 | target_r=8.0 | r_result=-1.07 | mfe_r=0.19 | mae_r=1.0 | giveback_r=1.22 | day_open_to_entry_pts=5.0 | pre60_move_pts=10.75 | dist_from_day_high_pts=6.5 | dist_from_day_low_pts=6.5 | after60_move_pts=11.25 | target_hit_after_exit=False
- date=2025-08-21 | entry_et=10:25 | side=long | level= | kind= | entry=6408.0 | stop=6383.25 | target=6606.0 | risk_ticks=99.0 | target_ticks=792.0 | exit=stop | exit_et=12:01 | mins_in_trade=95.6 | qty=1 | pnl=-126.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=99.0 | mfe_ticks=17.0 | heat_before_1R_ticks=151.0 | clean_entry=False | max_fav_by_close_ticks=17.0 | close_vs_entry_ticks=-76.0 | back_to_entry_60m_after_stop=False | target_reached_after_stop=False | with_day_move=True | exit_ticks=-100.0 | better_entry_30m_ticks=59.0 | best_exit_before_stop_ticks=17.0 | best_exit_et=10:29 | exit_capture_pct=-588 | next_level=4H 08-19 22:00 low | next_level_ticks=4.0 | trade=2025-08-21 10:25 long | trigger_et=10:25 | limit_placed_et=10:25 | fill_et=10:25 | wait_mins=0.7 | C=0.37 | swing=6408.25 | S=24.75 | str_h1=0.6 | str_h2=-0.54 | str_h3=0.22 | str_l1=0.5 | str_l2=1.0 | str_l3=0.33 | str_k1=1.0 | str_k2=-0.55 | str_k3=-0.46 | tp_level= | tp_index= | exit_price=6383.0 | risk_usd=123.75 | target_r=8.0 | r_result=-1.02 | mfe_r=0.17 | mae_r=1.0 | giveback_r=1.18 | day_open_to_entry_pts=12.75 | pre60_move_pts=17.75 | dist_from_day_high_pts=2.5 | dist_from_day_low_pts=32.5 | after60_move_pts=9.75 | target_hit_after_exit=False
- date=2025-09-23 | entry_et=09:36 | side=long | level= | kind= | entry=6752.0 | stop=6747.5 | target=6788.0 | risk_ticks=18.0 | target_ticks=144.0 | exit=stop | exit_et=10:03 | mins_in_trade=26.9 | qty=5 | pnl=-126.25 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=18.0 | mfe_ticks=18.0 | heat_before_1R_ticks=14.0 | clean_entry=False | max_fav_by_close_ticks=18.0 | close_vs_entry_ticks=-140.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-19.0 | better_entry_30m_ticks=18.0 | best_exit_before_stop_ticks=18.0 | best_exit_et=09:53 | exit_capture_pct=-106 | next_level=4H 09-22 18:00 high | next_level_ticks=5.0 | trade=2025-09-23 09:36 long | trigger_et=09:35 | limit_placed_et=09:35 | fill_et=09:36 | wait_mins=1.9 | C=0.42 | swing=6752.75 | S=4.5 | str_h1=0.2 | str_h2=-0.06 | str_h3=0.38 | str_l1=0.5 | str_l2=1.0 | str_l3=0.52 | str_k1=1.0 | str_k2=-0.73 | str_k3=-0.4 | tp_level= | tp_index= | exit_price=6747.25 | risk_usd=112.5 | target_r=8.0 | r_result=-1.12 | mfe_r=1.0 | mae_r=1.0 | giveback_r=2.06 | day_open_to_entry_pts=1.75 | pre60_move_pts=3.25 | dist_from_day_high_pts=3.0 | dist_from_day_low_pts=3.0 | after60_move_pts=8.25 | target_hit_after_exit=False
- date=2025-09-30 | entry_et=10:41 | side=short | level= | kind= | entry=6699.75 | stop=6711.0 | target=6609.75 | risk_ticks=45.0 | target_ticks=360.0 | exit=stop | exit_et=10:55 | mins_in_trade=13.9 | qty=2 | pnl=-118.0 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=45.0 | mfe_ticks=11.0 | heat_before_1R_ticks=175.0 | clean_entry=False | max_fav_by_close_ticks=27.0 | close_vs_entry_ticks=-164.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-46.0 | better_entry_30m_ticks=56.0 | best_exit_before_stop_ticks=11.0 | best_exit_et=10:43 | exit_capture_pct=-418 | next_level=4H 09-28 18:00 low | next_level_ticks=12.0 | trade=2025-09-30 10:41 short | trigger_et=10:40 | limit_placed_et=10:40 | fill_et=10:41 | wait_mins=1.9 | C=0.43 | swing=6696.75 | S=11.25 | str_h1=0.4 | str_h2=0.43 | str_h3=0.47 | str_l1=0.5 | str_l2=1.0 | str_l3=0.4 | str_k1=1.0 | str_k2=-0.93 | str_k3=-1.0 | tp_level= | tp_index= | exit_price=6711.25 | risk_usd=112.5 | target_r=8.0 | r_result=-1.05 | mfe_r=0.24 | mae_r=1.0 | giveback_r=1.27 | day_open_to_entry_pts=7.0 | pre60_move_pts=8.75 | dist_from_day_high_pts=13.25 | dist_from_day_low_pts=5.75 | after60_move_pts=18.25 | target_hit_after_exit=False
- date=2025-08-06 | entry_et=09:44 | side=short | level= | kind= | entry=6333.25 | stop=6344.25 | target=6245.25 | risk_ticks=44.0 | target_ticks=352.0 | exit=stop | exit_et=09:55 | mins_in_trade=10.8 | qty=2 | pnl=-115.5 | partial_qty=0 | partial_pnl=0.0 | mae_ticks=44.0 | mfe_ticks=17.0 | heat_before_1R_ticks=185.0 | clean_entry=False | max_fav_by_close_ticks=30.0 | close_vs_entry_ticks=-158.0 | back_to_entry_60m_after_stop=True | target_reached_after_stop=False | with_day_move=True | exit_ticks=-45.0 | better_entry_30m_ticks=71.0 | best_exit_before_stop_ticks=17.0 | best_exit_et=09:51 | exit_capture_pct=-265 | next_level=4H 08-05 22:00 low | next_level_ticks=7.0 | trade=2025-08-06 09:44 short | trigger_et=09:40 | limit_placed_et=09:40 | fill_et=09:44 | wait_mins=4.5 | C=0.38 | swing=6330.75 | S=11.0 | str_h1=0.4 | str_h2=-0.35 | str_h3=0.15 | str_l1=0.5 | str_l2=1.0 | str_l3=0.22 | str_k1=1.0 | str_k2=-0.3 | str_k3=-0.23 | tp_level= | tp_index= | exit_price=6344.5 | risk_usd=110.0 | target_r=8.0 | r_result=-1.05 | mfe_r=0.39 | mae_r=1.0 | giveback_r=1.41 | day_open_to_entry_pts=1.75 | pre60_move_pts=6.5 | dist_from_day_high_pts=5.75 | dist_from_day_low_pts=6.0 | after60_move_pts=18.75 | target_hit_after_exit=False

## Discrepancy audit

```
pnl_mismatch                       v5_blend__own    0
pnl_mismatch                       v7_guard__own    0
pnl_mismatch                       v7_guard_run8__own 0
pnl_mismatch                       v8_guard__own    0
pnl_mismatch                       v8_guard_run8__own 0
limit_fill_not_at_limit            v5_blend__own    0
limit_fill_not_at_limit            v7_guard__own    0
limit_fill_not_at_limit            v7_guard_run8__own 0
limit_fill_not_at_limit            v8_guard__own    0
limit_fill_not_at_limit            v8_guard_run8__own 0
stop_slippage_exceeded             v5_blend__own    0
stop_slippage_exceeded             v7_guard__own    0
stop_slippage_exceeded             v7_guard_run8__own 0
stop_slippage_exceeded             v8_guard__own    0
stop_slippage_exceeded             v8_guard_run8__own 0
loss_over_cap                      v5_blend__own    0
loss_over_cap                      v7_guard__own    0
loss_over_cap                      v7_guard_run8__own 0
loss_over_cap                      v8_guard__own    0
loss_over_cap                      v8_guard_run8__own 0
target_closer_than_min_r           v5_blend__own    0
target_closer_than_min_r           v7_guard__own    0
target_closer_than_min_r           v7_guard_run8__own 0
target_closer_than_min_r           v8_guard__own    0
target_closer_than_min_r           v8_guard_run8__own 0
trigger_outside_killzone           v5_blend__own    0
trigger_outside_killzone           v7_guard__own    0
trigger_outside_killzone           v7_guard_run8__own 0
trigger_outside_killzone           v8_guard__own    0
trigger_outside_killzone           v8_guard_run8__own 0
fill_outside_killzone              v5_blend__own    1
fill_outside_killzone              v7_guard__own    1
fill_outside_killzone              v7_guard_run8__own 1
fill_outside_killzone              v8_guard__own    1
fill_outside_killzone              v8_guard_run8__own 1
entry_at_or_after_flatten          v5_blend__own    0
entry_at_or_after_flatten          v7_guard__own    0
entry_at_or_after_flatten          v7_guard_run8__own 0
entry_at_or_after_flatten          v8_guard__own    0
entry_at_or_after_flatten          v8_guard_run8__own 0
flatten_exit_off_time              v5_blend__own    0
flatten_exit_off_time              v7_guard__own    0
flatten_exit_off_time              v7_guard_run8__own 0
flatten_exit_off_time              v8_guard__own    0
flatten_exit_off_time              v8_guard_run8__own 0
over_max_trades_per_day            v5_blend__own    0
over_max_trades_per_day            v7_guard__own    0
over_max_trades_per_day            v7_guard_run8__own 0
over_max_trades_per_day            v8_guard__own    0
over_max_trades_per_day            v8_guard_run8__own 0
after_daily_loss_limit             v5_blend__own    0
after_daily_loss_limit             v7_guard__own    0
after_daily_loss_limit             v7_guard_run8__own 0
after_daily_loss_limit             v8_guard__own    0
after_daily_loss_limit             v8_guard_run8__own 0
c_gate_violated                    v5_blend__own    0
c_gate_violated                    v7_guard__own    0
c_gate_violated                    v7_guard_run8__own 0
c_gate_violated                    v8_guard__own    0
c_gate_violated                    v8_guard_run8__own 0
entry_without_exit                 v5_blend__own    0
entry_without_exit                 v7_guard__own    0
entry_without_exit                 v7_guard_run8__own 0
entry_without_exit                 v8_guard__own    0
entry_without_exit                 v8_guard_run8__own 0
exit_without_entry                 v5_blend__own    0
exit_without_entry                 v7_guard__own    0
exit_without_entry                 v7_guard_run8__own 0
exit_without_entry                 v8_guard__own    0
exit_without_entry                 v8_guard_run8__own 0
overlapping_positions              v5_blend__own    0
overlapping_positions              v7_guard__own    0
overlapping_positions              v7_guard_run8__own 0
overlapping_positions              v8_guard__own    0
overlapping_positions              v8_guard_run8__own 0
qty_not_risk_sized                 v5_blend__own    0
qty_not_risk_sized                 v7_guard__own    0
qty_not_risk_sized                 v7_guard_run8__own 0
qty_not_risk_sized                 v8_guard__own    0
qty_not_risk_sized                 v8_guard_run8__own 0
signal_side_mismatch               v5_blend__own    0
signal_side_mismatch               v7_guard__own    0
signal_side_mismatch               v7_guard_run8__own 0
signal_side_mismatch               v8_guard__own    0
signal_side_mismatch               v8_guard_run8__own 0
cross_model_plan_differs           all              36
```
