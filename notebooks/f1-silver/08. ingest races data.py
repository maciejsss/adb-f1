# Databricks notebook source
# MAGIC %run "../includes/configuration"

# COMMAND ----------

# MAGIC %run "../includes/common_functions"

# COMMAND ----------

races_schema = StructType(
    [
        StructField("raceId", IntegerType(), False),
        StructField("year", IntegerType(), True),
        StructField("round", IntegerType(), True),
        StructField("circuitId", IntegerType(), True),
        StructField("name", StringType(), True),
        StructField("date", StringType(), True),
        StructField("time", StringType(), True),
        StructField("url", StringType(), True),
    ]
)

# COMMAND ----------

races_df = spark.read \
    .option("header", True) \
    .schema(races_schema) \
    .csv(f"{bronze_folder_path}/races.csv")

# COMMAND ----------

races_selected_df = races_df.select(
    col("raceId"),
    col("year"),
    col("round"),
    col("circuitId"),
    col("name"),
    col("date")
)

# COMMAND ----------

races_final_df = (
    races_selected_df.withColumnRenamed("raceId", "race_id")
    .withColumnRenamed("circuitId", "circuit_id")
    .withColumnRenamed("year", "race_year")
)

# COMMAND ----------

races_final_df.write.mode("overwrite").option("mergeSchema", "true").partitionBy("race_year").format("delta").saveAsTable("f1_silver.races")
