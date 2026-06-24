-- Executive KPI cards: latest year
SELECT
  kpi_name,
  ROUND(SUM(kpi_value), 2) AS total_value,
  unit
FROM main.test.gold_sustainability_kpis
WHERE year = 2025
GROUP BY
  kpi_name,
  unit
ORDER BY
  kpi_name;


-- KPI trend by year
SELECT
  year,
  kpi_name,
  ROUND(SUM(kpi_value), 2) AS total_value,
  unit
FROM main.test.gold_sustainability_kpis
GROUP BY
  year,
  kpi_name,
  unit
ORDER BY
  year,
  kpi_name;


-- KPI value by site for latest year
SELECT
  site,
  country,
  region,
  kpi_name,
  ROUND(SUM(kpi_value), 2) AS total_value,
  unit
FROM main.test.gold_sustainability_kpis
WHERE year = 2025
GROUP BY
  site,
  country,
  region,
  kpi_name,
  unit
ORDER BY
  kpi_name,
  total_value DESC;


-- KPI status summary
SELECT
  kpi_status,
  COUNT(*) AS record_count
FROM main.test.gold_sustainability_kpis
WHERE year = 2025
GROUP BY
  kpi_status
ORDER BY
  kpi_status;


-- KPIs needing attention
SELECT
  site AS Site,
  country AS Country,
  region AS Region,
  year AS Year,
  metric_category AS `Metric Category`,
  kpi_name AS `KPI Name`,
  ROUND(kpi_value, 2) AS `KPI Value`,
  unit AS Unit,
  ROUND(target_value, 2) AS `Target Value`,
  ROUND(target_variance, 2) AS `Target Variance`,
  ROUND(target_variance_pct, 2) AS `Target Variance %`,
  kpi_direction AS `KPI Direction`,
  kpi_status AS `KPI Status`
FROM
  main.test.gold_sustainability_kpis
WHERE
  year = 2025
  AND kpi_status = 'Needs attention'
ORDER BY
  metric_category,
  kpi_name,
  site;


-- Data quality summary FROM main.test.Silver layer
SELECT
  data_quality_status,
  COUNT(*) AS record_count
FROM main.test.silver_sustainability_metrics
GROUP BY
  data_quality_status
ORDER BY
  data_quality_status;


-- Invalid records for review
SELECT
  site,
  country,
  region,
  year,
  metric_category,
  metric_name,
  metric_name_raw,
  metric_value,
  unit,
  unit_raw,
  target_value,
  source_system,
  source_file,
  data_quality_status
FROM main.test.silver_sustainability_metrics
WHERE data_quality_status <> 'Valid'
ORDER BY
  data_quality_status,
  source_file,
  site;


