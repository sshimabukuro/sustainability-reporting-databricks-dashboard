# Databricks notebook source
# Databricks notebook: 03_gold_kpi_reporting
# Purpose: Create reporting-ready Gold KPI table from Silver sustainability metrics

silver_table_name = "main.test.silver_sustainability_metrics"
gold_table_name = "main.test.gold_sustainability_kpis"

# COMMAND ----------

# Read the Silver table

silver_df = spark.table(silver_table_name)

display(silver_df)

# COMMAND ----------

from pyspark.sql.functions import col, when, round, current_timestamp, abs

# COMMAND ----------

# Keep only valid Silver records

valid_silver_df = silver_df.filter(col("data_quality_status") == "Valid")

display(valid_silver_df)

# COMMAND ----------

# Create Gold KPI logic

gold_df = (
    valid_silver_df
    .withColumnRenamed("metric_name", "kpi_name")
    .withColumnRenamed("metric_value", "kpi_value")
    .withColumn(
        "target_variance",
        round(col("kpi_value") - col("target_value"), 2)
    )
    .withColumn(
        "target_variance_pct",
        round(((col("kpi_value") - col("target_value")) / col("target_value")) * 100, 2)
    )
)

# COMMAND ----------

# Add KPI status

gold_df = (
    gold_df
    .withColumn(
        "kpi_direction",
        when(
            col("kpi_name").isin(
                "Total energy consumed",
                "Water withdrawn",
                "Scope 1 emissions",
                "Scope 2 emissions",
                "TRIFR"
            ),
            "Lower is better"
        )
        .otherwise("Higher is better")
    )
    .withColumn(
        "kpi_status",
        when(
            (col("kpi_direction") == "Lower is better") &
            (col("kpi_value") <= col("target_value")),
            "On target"
        )
        .when(
            (col("kpi_direction") == "Higher is better") &
            (col("kpi_value") >= col("target_value")),
            "On target"
        )
        .when(
            abs(col("target_variance_pct")) <= 5,
            "Monitor"
        )
        .otherwise("Needs attention")
    )
)

# COMMAND ----------

# Select final Gold columns

gold_df = gold_df.select(
    "site",
    "country",
    "region",
    "year",
    "metric_category",
    "kpi_name",
    "kpi_value",
    "unit",
    "target_value",
    "target_variance",
    "target_variance_pct",
    "kpi_direction",
    "kpi_status",
    "source_system",
    "source_file",
    "data_quality_status",
    "silver_processed_timestamp"
).withColumn(
    "gold_processed_timestamp",
    current_timestamp()
)

display(gold_df)

# COMMAND ----------

# Save the Gold table

gold_df.write.mode("overwrite").saveAsTable(gold_table_name)

# COMMAND ----------

# Confirm the Gold table

display(spark.sql("""
SELECT *
FROM main.test.gold_sustainability_kpis
LIMIT 20
"""))

# COMMAND ----------

# Check the row count

display(spark.sql("""
SELECT COUNT(*) AS row_count
FROM main.test.gold_sustainability_kpis
"""))

# COMMAND ----------

# Check KPI status summary

display(spark.sql("""
SELECT
    kpi_status,
    COUNT(*) AS kpi_count
FROM main.test.gold_sustainability_kpis
GROUP BY kpi_status
"""))

# COMMAND ----------

# Check metric categories

display(spark.sql("""
SELECT
  metric_category,
  COUNT(*) AS record_count
FROM main.test.gold_sustainability_kpis
GROUP BY metric_category
ORDER BY metric_category
"""))
