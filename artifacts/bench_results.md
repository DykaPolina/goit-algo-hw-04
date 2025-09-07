# Sorting Benchmarks

| Pattern | Algorithm | n=1000 | n=5000 | n=10000 |
|---|---|---|---|---|
| random | insertion | 0.011509s | 0.320021s | 1.307879s |
| random | merge | 0.000977s | 0.006165s | 0.013526s |
| random | timsort | 0.000053s | 0.000383s | 0.000834s |
| sorted | insertion | 0.000057s | 0.000320s | 0.000644s |
| sorted | merge | 0.000693s | 0.003988s | 0.008703s |
| sorted | timsort | 0.000003s | 0.000019s | 0.000033s |
| reversed | insertion | 0.022374s | 0.629538s | 2.544968s |
| reversed | merge | 0.000684s | 0.004040s | 0.008598s |
| reversed | timsort | 0.000003s | 0.000019s | 0.000036s |
| nearly_sorted | insertion | 0.002834s | 0.075262s | 0.306272s |
| nearly_sorted | merge | 0.000894s | 0.005441s | 0.012072s |
| nearly_sorted | timsort | 0.000032s | 0.000199s | 0.000452s |