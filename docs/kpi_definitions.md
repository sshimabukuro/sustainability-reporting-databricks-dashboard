# KPI Definitions

## Overview

This document defines the KPIs used in the sustainability reporting dashboard.

The KPIs are based on mock sustainability-style metrics and are used to demonstrate reporting, target monitoring, and dashboard-ready Gold data design.

The values in this project are synthetic and do not represent any real company results.

## KPI Direction

Each KPI has a direction that determines how performance is evaluated against a target.

| KPI Direction      | Meaning                                                           |
| ------------------ | ----------------------------------------------------------------- |
| `Higher is better` | A KPI value above or equal to the target is considered on target. |
| `Lower is better`  | A KPI value below or equal to the target is considered on target. |

## KPI Status Logic

The Gold layer assigns each KPI one of three statuses.

| KPI Status        | Meaning                                                                 |
| ----------------- | ----------------------------------------------------------------------- |
| `On target`       | The KPI is meeting or beating the target based on its direction.        |
| `Monitor`         | The KPI is close to the target, within 5 percentage points of variance. |
| `Needs attention` | The KPI is outside the target range and may require follow-up.          |

## KPI List

| KPI Name                          | Category      | Unit          | Direction        | Description                                                                     |
| --------------------------------- | ------------- | ------------- | ---------------- | ------------------------------------------------------------------------------- |
| `Ore processed`                   | Production    | `kt`          | Higher is better | Measures the amount of ore processed during the reporting period.               |
| `Gold equivalent ounces produced` | Production    | `koz`         | Higher is better | Measures production output in gold equivalent ounces.                           |
| `Total energy consumed`           | Energy        | `GJ`          | Lower is better  | Measures total energy consumption across operations.                            |
| `Renewable energy consumed`       | Energy        | `GJ`          | Higher is better | Measures the amount of energy consumed from renewable sources.                  |
| `Water withdrawn`                 | Water         | `m3`          | Lower is better  | Measures total water withdrawn for operational use.                             |
| `Water recycled`                  | Water         | `m3`          | Higher is better | Measures the volume of water recycled or reused.                                |
| `Scope 1 emissions`               | GHG Emissions | `tonnes CO2e` | Lower is better  | Measures direct greenhouse gas emissions from owned or controlled sources.      |
| `Scope 2 emissions`               | GHG Emissions | `tonnes CO2e` | Lower is better  | Measures indirect greenhouse gas emissions from purchased energy.               |
| `TRIFR`                           | Safety        | `rate`        | Lower is better  | Total Recordable Injury Frequency Rate. Used as a safety performance indicator. |
| `Community investment`            | Community     | `USD`         | Higher is better | Measures financial investment in community initiatives.                         |

## Calculated Fields

### Target Variance

The difference between the KPI value and the target value.

```text
target_variance = kpi_value - target_value
```

### Target Variance Percentage

The percentage difference between the KPI value and the target value.

```text
target_variance_pct = ((kpi_value - target_value) / target_value) * 100
```

### KPI Status

The KPI status is calculated using the KPI direction, KPI value, target value, and target variance percentage.

For KPIs where lower is better:

```text
If kpi_value <= target_value, then On target
If target variance percentage is within 5%, then Monitor
Otherwise, Needs attention
```

For KPIs where higher is better:

```text
If kpi_value >= target_value, then On target
If target variance percentage is within 5%, then Monitor
Otherwise, Needs attention
```

## Reporting Notes

The dashboard is designed for exploratory and management reporting.

Some visuals may include KPIs with different units. These visuals should be interpreted carefully and used to identify patterns or areas for follow-up, not for direct unit-to-unit comparison.

For certified reporting, single-KPI views or normalized measures should be used. For example:

```text
Water withdrawn per ore processed
Energy consumed per ore processed
GHG emissions per gold equivalent ounce produced
```

## Governance Notes

KPI definitions should be documented and reviewed with business stakeholders before being used in certified reporting.

In this project, the KPI definitions are simplified for portfolio purposes. The main goal is to demonstrate how KPI logic can be documented, transformed, and delivered through a governed reporting workflow.
