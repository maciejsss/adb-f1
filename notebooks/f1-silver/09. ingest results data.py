# Databricks notebook source
# MAGIC %run "../includes/configuration"

# COMMAND ----------

# MAGIC %run "../includes/common_functions"

# COMMAND ----------

results_schema = StructType(
    [   
        StructField("resultId", IntegerType(), False),
        StructField("raceId", IntegerType(), True),
        StructField("driverId", IntegerType(), True),
        StructField("constructorId", IntegerType(), True),
        StructField("number", IntegerType(), True),
        StructField("grid", IntegerType(), True),
        StructField("position", IntegerType(), True),
        StructField("positionOrder", IntegerType(), True),
        StructField("positionText", StringType(), True),
        StructField("points", FloatType(), True),
        StructField("laps", IntegerType(), True),
        StructField("time", StringType(), True),
        StructField("milliseconds", IntegerType(), True),
        StructField("fastestLap", IntegerType(), True),
        StructField("rank", IntegerType(), True),
        StructField("fastestLapSpeed", StringType(), True),
        StructField("fastestLapTime", StringType(), True),
        StructField("statusId", IntegerType(), True),
    ]
)

# COMMAND ----------

results_df = spark.read \
    .schema(results_schema) \
    .json(f"{bronze_folder_path}/results.json")

# COMMAND ----------

results_final_df = (
    results_df
    .withColumn("ingestion_time", current_timestamp())
    .withColumnRenamed("resultId", "result_id")
    .withColumnRenamed("raceId", "race_id")
    .withColumnRenamed("driverId", "driver_id")
    .withColumnRenamed("constructorId", "constructor_id")
    .withColumnRenamed("positionText", "position_text")
    .withColumnRenamed("positionorder", "position_order")
    .withColumnRenamed("fastestLapSpeed", "fastest_lap_speed")
    .withColumnRenamed("fastestLapTime", "fastest_lap_time")
    .withColumnRenamed("fastestLap", "fastest_lap")
    .drop(col("statusId"))
)

# COMMAND ----------

results_final_df.groupBy("race_id", "driver_id").count().orderBy(desc("count")).display()

# COMMAND ----------

result_deduped_df = results_final_df.dropDuplicates(["race_id", "driver_id"])

# COMMAND ----------

result_deduped_df.write.mode("overwrite").format("delta").saveAsTable("f1_silver.results")