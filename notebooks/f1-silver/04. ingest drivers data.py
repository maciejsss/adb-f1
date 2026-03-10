# Databricks notebook source
# MAGIC %run "../includes/configuration"

# COMMAND ----------

# MAGIC %run "../includes/common_functions"

# COMMAND ----------

name_schema = StructType(
    [
        StructField("forename", StringType(), True),
        StructField("surname", StringType(), True),
    ]
)

# COMMAND ----------

driver_schema = StructType(
    [   
        StructField("driverId", IntegerType(), True),
        StructField("driverRef", StringType(), True),
        StructField("number", StringType(), True),
        StructField("code", StringType(), True),
        StructField("name", name_schema, True),
        StructField("dob", StringType(), True),
        StructField("nationality", StringType(), True),
        StructField("url", StringType(), True)
    ]
)

# COMMAND ----------

drivers_df = spark.read \
    .schema(driver_schema) \
    .json(f"{bronze_folder_path}/drivers.json")

# COMMAND ----------

drivers_final_df = drivers_df \
    .withColumn("ingestion_time", current_timestamp()) \
    .withColumn("name", concat(col("name.forename"), lit(" "), col("name.surname"))) \
    .withColumnRenamed("driverId", "driver_id") \
    .withColumnRenamed("driverRef", "driver_ref") \
    .drop(col("url"))

# COMMAND ----------

drivers_final_df.write.mode("overwrite").format("delta").saveAsTable("f1_silver.drivers")