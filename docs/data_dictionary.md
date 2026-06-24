# Data Dictionary

## Overview

This document describes the main fields used in the sustainability reporting project.

The project uses three main tables:

* `bronze_sustainability_metrics`
* `silver_sustainability_metrics`
* `gold_sustainability_kpis`

The Bronze table keeps the raw data close to the original CSV.
The Silver table cleans and standardizes the data.
The Gold table prepares the data for KPI reporting and dashboard use.

## Bronze Table: `bronze_sustainability_metrics`

| Column                | Description                                           | Example                 |
| --------------------- | ----------------------------------------------------- | ----------------------- |
| `site`                | Operating site or location name.                      | Paracatu                |
| `country`             | Country where the site is located.                    | Brazil                  |
| `region`              | Geographic region for the site.                       | South America           |
| `year`                | Reporting year from the raw file.                     | 2025                    |
| `metric_category`     | Business category of the metric.                      | Water                   |
| `metric_name`         | Raw metric name from the source file.                 | Water Withdrawn         |
| `metric_value`        | Raw reported metric value.                            | 15850000                |
| `unit`                | Raw unit of measure from the source file.             | m³                      |
| `target_value`        | Target or benchmark value for the metric.             | 15200000                |
| `source_system`       | Mock source system where the data came from.          | Environmental Reporting |
| `source_file`         | Mock source file name.                                | water_2025.csv          |
| `load_date`           | Date the file was loaded into the project.            | 2026-06-23              |
| `ingestion_timestamp` | Timestamp added when the data was loaded into Bronze. | System-generated        |
| `source_file_path`    | File path captured during ingestion.                  | System-generated        |

## Silver Table: `silver_sustainability_metrics`

| Column                       | Description                                                 | Example                 |
| ---------------------------- | ----------------------------------------------------------- | ----------------------- |
| `site`                       | Cleaned operating site or location name.                    | Paracatu                |
| `country`                    | Cleaned country name.                                       | Brazil                  |
| `region`                     | Cleaned geographic region.                                  | South America           |
| `year`                       | Reporting year converted to integer.                        | 2025                    |
| `metric_category`            | Cleaned business category of the metric.                    | Water                   |
| `metric_name`                | Standardized metric name used for reporting.                | Water withdrawn         |
| `metric_name_raw`            | Original metric name from the raw data.                     | Water Withdrawn         |
| `metric_value`               | Metric value converted to numeric format.                   | 15850000                |
| `unit`                       | Standardized unit of measure.                               | m3                      |
| `unit_raw`                   | Original unit from the raw data.                            | m³                      |
| `target_value`               | Target value converted to numeric format.                   | 15200000                |
| `source_system`              | Source system associated with the record.                   | Environmental Reporting |
| `source_file`                | Source file associated with the record.                     | water_2025.csv          |
| `load_date`                  | Original load date from the raw file.                       | 2026-06-23              |
| `data_quality_status`        | Validation result for the record.                           | Valid                   |
| `silver_processed_timestamp` | Timestamp added when the Silver transformation was applied. | System-generated        |

## Gold Table: `gold_sustainability_kpis`

| Column                       | Description                                                 | Example                 |
| ---------------------------- | ----------------------------------------------------------- | ----------------------- |
| `site`                       | Operating site or location name.                            | Paracatu                |
| `country`                    | Country where the site is located.                          | Brazil                  |
| `region`                     | Geographic region for the site.                             | South America           |
| `year`                       | Reporting year.                                             | 2025                    |
| `metric_category`            | Business category of the KPI.                               | Water                   |
| `kpi_name`                   | Business-friendly KPI name used in the dashboard.           | Water withdrawn         |
| `kpi_value`                  | KPI value used for reporting.                               | 15850000                |
| `unit`                       | Standardized unit of measure.                               | m3                      |
| `target_value`               | Target or benchmark value for the KPI.                      | 15200000                |
| `target_variance`            | Difference between KPI value and target value.              | 650000                  |
| `target_variance_pct`        | Percentage difference between KPI value and target value.   | 4.28                    |
| `kpi_direction`              | Indicates whether higher or lower values are better.        | Lower is better         |
| `kpi_status`                 | Status based on KPI value, target value, and KPI direction. | Monitor                 |
| `source_system`              | Source system associated with the record.                   | Environmental Reporting |
| `source_file`                | Source file associated with the record.                     | water_2025.csv          |
| `data_quality_status`        | Validation status inherited from the Silver layer.          | Valid                   |
| `silver_processed_timestamp` | Timestamp from the Silver layer processing step.            | System-generated        |
| `gold_processed_timestamp`   | Timestamp added when the Gold table was created.            | System-generated        |

## Data Quality Status Values

| Status                            | Meaning                                                             |
| --------------------------------- | ------------------------------------------------------------------- |
| `Valid`                           | Record passed all validation rules and can be used for reporting.   |
| `Invalid - missing metric value`  | The metric value is missing and cannot be used in KPI calculations. |
| `Invalid - missing year`          | The reporting year is missing.                                      |
| `Invalid - unit not recognized`   | The unit does not match the expected unit rules.                    |
| `Invalid - negative metric value` | The metric value is negative when a negative value is not expected. |

## Notes

Invalid records are preserved in the Silver layer for transparency and review.

Only records with `data_quality_status = 'Valid'` are included in the Gold reporting layer.
