# Sustainability Reporting Databricks Dashboard

## Project Overview

This project demonstrates how raw sustainability metrics can be transformed into trusted, dashboard-ready KPIs using Databricks Lakehouse concepts.

The project uses a simple Bronze, Silver, and Gold workflow:

* **Bronze:** raw sustainability metrics loaded from CSV
* **Silver:** cleaned and standardized data with data quality checks
* **Gold:** reporting-ready KPI table for dashboard consumption
* **Dashboard:** Databricks Dashboard with executive KPIs, KPI monitoring, and data quality review

The goal of this project is to show how trusted reporting can be built close to the data, with clear KPI definitions, data quality rules, and governance thinking.

## Business Scenario

A sustainability reporting team needs to monitor key operational and ESG-style metrics across multiple sites and regions.

The business wants to understand:

* How sustainability KPIs are trending over time
* Which sites may require further investigation
* Which KPIs are on target or need attention
* Whether the data used for reporting passed quality checks
* How raw data moves through a governed reporting workflow

This project uses mock data only. The values are synthetic and do not represent any real company results.

## Tools Used

* Databricks Free Edition
* PySpark
* SQL
* Databricks Dashboards
* GitHub

## Project Structure

```text
sustainability-reporting-databricks-dashboard/
│
├── data/
│   └── sustainability_metrics_raw.csv
│
├── notebooks/
│   ├── 01_bronze_load.py
│   ├── 02_silver_clean_transform.py
│   └── 03_gold_kpi_reporting.py
│
├── sql/
│   └── dashboard_queries.sql
│
├── dashboards/
│   └── screenshots/
│       ├── 01_executive_overview.png
│       ├── 02_kpi_monitoring.png
│       └── 03_data_quality.png
│
├── docs/
│   ├── data_dictionary.md
│   ├── kpi_definitions.md
│   └── data_lineage.md
│
└── README.md
```

## Data Workflow

### 1. Bronze Layer

The Bronze layer loads the raw CSV data with minimal transformation.

Purpose:

* Preserve the original source structure
* Keep raw values available for traceability
* Add ingestion metadata
* Create the starting point for downstream processing

Output table:

```text
bronze_sustainability_metrics
```

### 2. Silver Layer

The Silver layer cleans and standardizes the raw data.

Main transformations:

* Trim text fields
* Standardize metric names
* Standardize units
* Convert year to integer
* Convert metric and target values to numeric fields
* Add data quality status
* Preserve invalid records for review

Output table:

```text
silver_sustainability_metrics
```

Invalid records are not deleted. They are kept in the Silver layer with a `data_quality_status` value so they can be reviewed and audited.

### 3. Gold Layer

The Gold layer creates a reporting-ready KPI table.

Main logic:

* Keep only records where `data_quality_status = 'Valid'`
* Rename business-friendly KPI fields
* Calculate variance from target
* Calculate variance percentage
* Add KPI direction
* Add KPI status

Output table:

```text
gold_sustainability_kpis
```

The Gold layer is used for dashboard reporting.

## Dashboard Pages

The Databricks Dashboard has three pages.

### 1. Executive Overview

This page provides a high-level view of sustainability KPIs.

It includes:

* KPI cards
* KPI trends over time
* Site comparison view

The Site Comparison chart is intended as an exploratory view. Because selected KPIs may use different units, it is not intended for direct unit-to-unit comparison. It helps identify patterns and potential areas for further investigation. For example, if one site shows higher water withdrawn than others, it may lead to a deeper review of site size, production volume, operating context, or water efficiency.

For certified reporting, a single-KPI view or normalized metrics such as water withdrawn per ore processed would be more appropriate.

### 2. KPI Monitoring

This page focuses on management reporting and action areas.

It includes:

* KPIs needing attention
* Average variance from target
* Number of sites affected
* KPI status by category
* Variance from target by KPI and site
* Detailed KPI monitoring table

This page helps identify which metrics may need follow-up or deeper business review.

### 3. Data Quality

This page supports data governance and transparency.

It includes:

* Total records checked
* Valid records
* Invalid records
* Data quality status summary
* Invalid records for review

The dashboard shows that invalid records are preserved in the Silver layer for transparency, while the Gold layer only uses valid records for reporting.

## Example KPIs

The mock dataset includes sustainability-style metrics such as:

* Ore processed
* Gold equivalent ounces produced
* Total energy consumed
* Renewable energy consumed
* Water withdrawn
* Water recycled
* Scope 1 emissions
* Scope 2 emissions
* TRIFR
* Community investment

## Data Quality Rules

The Silver layer flags records as invalid when:

* Metric value is missing
* Year is missing
* Unit is not recognized
* Metric value is negative

Example statuses:

```text
Valid
Invalid - missing metric value
Invalid - missing year
Invalid - unit not recognized
Invalid - negative metric value
```

## Key Learning Outcomes

This project demonstrates:

* Databricks Lakehouse concepts
* Bronze, Silver, and Gold data layers
* PySpark transformations
* Data quality checks
* KPI definition and target monitoring
* Dashboard-ready Gold data design
* Databricks Dashboard creation
* Governance thinking for trusted reporting

## Portfolio Relevance

This project is designed to show practical understanding of how raw data can be transformed into trusted reporting outputs.

It is especially relevant to roles involving:

* Reporting and analytics
* Business intelligence
* Data modelling
* KPI reporting
* Data quality
* Data governance
* Self-service analytics
* Databricks Lakehouse concepts

## Project Summary

This project shows how a simple sustainability dataset can move through a governed reporting workflow:

```text
Raw CSV → Bronze table → Silver cleaned table → Gold KPI table → Databricks Dashboard
```

The final dashboard provides executive reporting, KPI monitoring, and data quality visibility.
