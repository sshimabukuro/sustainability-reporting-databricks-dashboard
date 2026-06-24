# Data Lineage

## Overview

This document explains how data moves through the sustainability reporting project.

The project follows a simple Databricks Lakehouse-style workflow:

```text
Raw CSV → Bronze table → Silver table → Gold table → Databricks Dashboard
```

The goal is to show how raw data can be transformed into trusted, dashboard-ready KPIs while keeping transparency and data quality controls.

## Source Data

The source file is a mock CSV file:

```text
data/sustainability_metrics_raw.csv
```

The file contains synthetic sustainability-style metrics by:

* Site
* Country
* Region
* Year
* Metric category
* Metric name
* Metric value
* Unit
* Target value
* Source system
* Source file
* Load date

The data is synthetic and does not represent real company results.

## Step 1: Bronze Layer

Notebook:

```text
notebooks/01_bronze_load.py
```

Output table:

```text
bronze_sustainability_metrics
```

Purpose:

* Load the raw CSV file into Databricks
* Preserve the original source structure
* Add ingestion metadata
* Keep raw data available for traceability

Main actions:

* Read the CSV file
* Keep original columns
* Add `ingestion_timestamp`
* Add `source_file_path`
* Save the result as a Bronze table

The Bronze layer is the raw landing area.

## Step 2: Silver Layer

Notebook:

```text
notebooks/02_silver_clean_transform.py
```

Input table:

```text
bronze_sustainability_metrics
```

Output table:

```text
silver_sustainability_metrics
```

Purpose:

* Clean and standardize the raw data
* Convert data types
* Apply data quality rules
* Preserve invalid records for review

Main actions:

* Trim text fields
* Standardize metric names
* Standardize units
* Convert `year` to integer
* Convert `metric_value` and `target_value` to numeric values
* Add `data_quality_status`
* Add `silver_processed_timestamp`

The Silver layer keeps both valid and invalid records.

Invalid records are not deleted. They remain available for transparency, review, and auditability.

## Step 3: Gold Layer

Notebook:

```text
notebooks/03_gold_kpi_reporting.py
```

Input table:

```text
silver_sustainability_metrics
```

Output table:

```text
gold_sustainability_kpis
```

Purpose:

* Create a reporting-ready KPI table
* Include only valid records
* Add business-friendly KPI fields
* Prepare data for dashboard reporting

Main actions:

* Filter records where `data_quality_status = 'Valid'`
* Rename `metric_name` to `kpi_name`
* Rename `metric_value` to `kpi_value`
* Calculate `target_variance`
* Calculate `target_variance_pct`
* Add `kpi_direction`
* Add `kpi_status`
* Add `gold_processed_timestamp`

The Gold layer is the certified reporting-style layer for this project.

## Step 4: Dashboard Layer

Dashboard:

```text
Sustainability KPI Reporting Dashboard
```

Dashboard pages:

* Executive Overview
* KPI Monitoring
* Data Quality

Main dashboard sources:

```text
gold_sustainability_kpis
silver_sustainability_metrics
```

The Gold table is used for executive KPIs, trends, site comparison, and KPI monitoring.

The Silver table is used for data quality reporting and invalid record review.

## Data Flow Summary

| Layer     | Input                  | Output                           | Purpose                                    |
| --------- | ---------------------- | -------------------------------- | ------------------------------------------ |
| Source    | Mock CSV               | `sustainability_metrics_raw.csv` | Raw source file                            |
| Bronze    | CSV                    | `bronze_sustainability_metrics`  | Raw data preservation                      |
| Silver    | Bronze table           | `silver_sustainability_metrics`  | Cleaning, standardization, data quality    |
| Gold      | Silver table           | `gold_sustainability_kpis`       | Reporting-ready KPIs                       |
| Dashboard | Gold and Silver tables | Databricks Dashboard             | Business reporting and data quality review |

## Data Quality Flow

Data quality checks happen in the Silver layer.

Records can receive statuses such as:

```text
Valid
Invalid - missing metric value
Invalid - missing year
Invalid - unit not recognized
Invalid - negative metric value
```

Only records with:

```text
data_quality_status = 'Valid'
```

are included in the Gold table.

Invalid records remain in the Silver table and are displayed in the Data Quality dashboard page.

## Governance Rationale

This workflow supports trusted reporting because:

* Raw data is preserved in Bronze
* Cleaning rules are applied in Silver
* Invalid records are visible and auditable
* Gold contains only valid records for dashboard reporting
* KPI logic is documented
* Dashboard users can see both business KPIs and data quality results

## Project Lineage Diagram

```text
data/sustainability_metrics_raw.csv
        |
        v
bronze_sustainability_metrics
        |
        v
silver_sustainability_metrics
        |                         \
        |                          \
        v                           v
gold_sustainability_kpis       Data Quality Dashboard
        |
        v
Executive Overview and KPI Monitoring Dashboard
```

## Summary

The project demonstrates a simple governed reporting workflow:

```text
Raw data is loaded, cleaned, validated, transformed into KPIs, and visualized in a Databricks Dashboard.
```

This approach supports transparency, reporting consistency, and better business decision-making.
