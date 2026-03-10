# Databricks notebook source
# MAGIC %run "../includes/configuration"

# COMMAND ----------

# MAGIC %run "../includes/common_functions"

# COMMAND ----------

pit_stops_schema = StructType(
    [
        StructField("driverId", IntegerType(), False),
        StructField("raceId", IntegerType(), True),
        StructField("stop", IntegerType(), True),
        StructField("lap", IntegerType(), True),
        StructField("time", StringType(), True),
        StructField("duration", StringType(), True),
        StructField("milliseconds", IntegerType(), True),
    ]
)

# COMMAND ----------

pit_stops_df = spark.read \
    .option("multiLine",True) \
    .schema(pit_stops_schema) \
    .json(f"{bronze_folder_path}/pit_stops.json")

# COMMAND ----------

pit_stops_final_df = pit_stops_df \
    .withColumn("ingestion_date", current_timestamp()) \
    .withColumnRenamed("driverId", "driver_id") \
    .withColumnRenamed("raceId", "race_id") 

# COMMAND ----------

pit_stops_final_df.write.mode("overwrite").format("delta").saveAsTable("f1_silver.pitstops")