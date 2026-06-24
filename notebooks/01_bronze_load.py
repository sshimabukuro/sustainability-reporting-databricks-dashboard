# Databricks notebook source
# Databricks notebook: 01_bronze_load
# Purpose: Load raw sustainability metrics into the Bronze layer

from pyspark.sql.functions import current_timestamp, col

# Update this path if Databricks gives you a different file path
raw_file_path = "/Volumes/main/test/raw_data/sustainability_metrics_raw.csv"

bronze_table_name = "main.test.bronze_sustainability_metrics"

# Read raw CSV
bronze_df = (
    spark.read
    .option("header", "true")
    .option("inferSchema", "false")
    .csv(raw_file_path)
)

# Add basic ingestion metadata
bronze_df = (
    bronze_df
    .withColumn("ingestion_timestamp", current_timestamp())
    .withColumn("source_file_path", col("_metadata.file_path"))
)

# Save as Bronze table
bronze_df.write.mode("overwrite").saveAsTable(bronze_table_name)

# Preview
display(bronze_df)

# COMMAND ----------

display(spark.sql("SELECT * FROM main.test.bronze_sustainability_metrics LIMIT 20"))

# COMMAND ----------

spark.sql("""
SELECT COUNT(*) AS row_count
FROM main.test.bronze_sustainability_metrics
""").show()