-- NYC water-debt-only share by zip (sample csv)
SELECT zip_code, COUNT(*) AS parcels, SUM(CASE WHEN water_debt_only='Y' THEN 1 ELSE 0 END) AS water_only
FROM read_csv_auto('sample_data/screen_sample_100.csv') GROUP BY 1 ORDER BY 3 DESC LIMIT 25;
