# Databricks notebook source
# Databricks notebook: 02_silver_clean_transform
# Purpose: Clean Bronze sustainability metrics and create the Silver layer

bronze_table_name = "main.test.bronze_sustainability_metrics"
silver_table_name = "main.test.silver_sustainability_metrics"

# COMMAND ----------

bronze_df = spark.table(bronze_table_name)

display(bronze_df)

# COMMAND ----------

# Display counts by key columns for data profiling

display(
    bronze_df.groupBy("metric_category").count().orderBy("metric_category")
)

display(
    bronze_df.groupBy("metric_name").count().orderBy("metric_name")
)

display(
    bronze_df.groupBy("unit").count().orderBy("unit")
)

display(
    bronze_df.groupBy("source_system").count().orderBy("source_system")
)

# COMMAND ----------

# Clean and transform Bronze data to create Silver DataFrame

from pyspark.sql.functions import col, trim, when, lower, current_timestamp

silver_df = (
    bronze_df
    # Remove duplicates
    .dropDuplicates()
    
    # Remove extra spaces from text columns
    .withColumn("site", trim(col("site")))
    .withColumn("country", trim(col("country")))
    .withColumn("region", trim(col("region")))
    .withColumn("metric_category", trim(col("metric_category")))
    .withColumn("metric_name_raw", trim(col("metric_name")))
    .withColumn("unit_raw", trim(col("unit")))
    .withColumn("source_system", trim(col("source_system")))
    .withColumn("source_file", trim(col("source_file")))

    # Convert data types
    .withColumn("year", col("year").cast("int"))
    .withColumn("metric_value", col("metric_value").cast("double"))
    .withColumn("target_value", col("target_value").cast("double"))

    # Standardize metric names
    .withColumn(
        "metric_name",
        when(lower(col("metric_name_raw")) == "water withdrawn", "Water withdrawn")
        .when(lower(col("metric_name_raw")) == "water recycled", "Water recycled")
        .when(lower(col("metric_name_raw")) == "total energy consumed", "Total energy consumed")
        .when(lower(col("metric_name_raw")) == "renewable energy consumed", "Renewable energy consumed")
        .when(lower(col("metric_name_raw")) == "scope 1 emissions", "Scope 1 emissions")
        .when(lower(col("metric_name_raw")) == "scope 2 emissions", "Scope 2 emissions")
        .when(lower(col("metric_name_raw")) == "ore processed", "Ore processed")
        .when(lower(col("metric_name_raw")) == "gold equivalent ounces produced", "Gold equivalent ounces produced")
        .when(lower(col("metric_name_raw")) == "trifr", "TRIFR")
        .when(lower(col("metric_name_raw")) == "community investment", "Community investment")
        .otherwise(col("metric_name_raw"))
    )

    # Standardize units
    .withColumn(
        "unit",
        when(col("unit_raw") == "m³", "m3")
        .when(lower(col("unit_raw")) == "percentage", "invalid_unit")
        .otherwise(col("unit_raw"))
    )

    # Add Silver processing timestamp
    .withColumn("silver_processed_timestamp", current_timestamp())
)

# COMMAND ----------

# Add data quality status

silver_df = (
    silver_df
    .withColumn(
        "data_quality_status",
        when(col("metric_value").isNull(), "Invalid - missing metric value")
        .when(col("year").isNull(), "Invalid - missing year")
        .when(col("unit") == "invalid_unit", "Invalid - unit not recognized")
        .when(col("metric_value") < 0, "Invalid - negative metric value")
        .otherwise("Valid")
    )
)

# COMMAND ----------

# Select final Silver columns

silver_df = silver_df.select(
    "site",
    "country",
    "region",
    "year",
    "metric_category",
    "metric_name",
    "metric_name_raw",
    "metric_value",
    "unit",
    "unit_raw",
    "target_value",
    "source_system",
    "source_file",
    "load_date",
    "data_quality_status",
    "silver_processed_timestamp"
)

display(silver_df)

# COMMAND ----------

# Check data quality results

display(
    silver_df
    .groupBy("data_quality_status")
    .count()
    .orderBy("data_quality_status")
)

# COMMAND ----------

display(
    silver_df
    .filter(col("data_quality_status") != "Valid")
)

# COMMAND ----------

# Save the Silver table

silver_df.write.mode("overwrite").saveAsTable(silver_table_name)

# COMMAND ----------

# Confirm the Silver table was created

display(spark.sql("""
SELECT *
FROM main.test.silver_sustainability_metrics
LIMIT 20
"""))

# COMMAND ----------

# Check the row count

spark.sql("""
SELECT COUNT(*) AS row_count
FROM main.test.silver_sustainability_metrics
""").show()