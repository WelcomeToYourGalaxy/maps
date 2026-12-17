cd /home/claude/work/sb/data
curl -sS -m 120 -o bis_tc_all.csv "https://stats.bis.org/api/v2/data/dataflow/BIS/WS_TC/2.0/Q..P.A.M.770.A?startPeriod=2024-Q1&format=csv"
curl -sS -m 120 -o bis_tc_bank.csv "https://stats.bis.org/api/v2/data/dataflow/BIS/WS_TC/2.0/Q..P.B.M.770.A?startPeriod=2024-Q1&format=csv"
wc -l bis_tc_*.csv
