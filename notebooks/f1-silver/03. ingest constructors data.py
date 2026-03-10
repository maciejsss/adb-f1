# Databricks notebook source
# MAGIC %run "../includes/configuration"

# COMMAND ----------

# MAGIC %run "../includes/common_functions"

# COMMAND ----------

constructors_schema = StructType(
    [
        StructField("constructorId", IntegerType(), True),
        StructField("constructorRef", StringType(), True),
        StructField("name", StringType(), True),
        StructField("nationality", StringType(), True),
        StructField("url", StringType(), True),
    ]
)

# COMMAND ----------

constructors_df = spark.read \
    .schema(constructors_schema) \
    .json(f"{bronze_folder_path}/constructors.json") \
    .withColumn("ingestion_time", current_timestamp()) \
    .withColumnRenamed("constructorId", "constructor_id") \
    .withColumnRenamed("constructorRef", "constructor_ref") 

# COMMAND ----------

constructors_final_df = constructors_df.select(
    col("constructor_id"),
    col("constructor_ref"),
    col("name"),
    col("nationality"),
    col("ingestion_time")
)
     

# COMMAND ----------

constructors_final_df.write.mode("overwrite").format("delta").saveAsTable("f1_silver.constructors")
