# Databricks notebook source
# MAGIC %run "../includes/configuration"

# COMMAND ----------

# MAGIC %run "../includes/common_functions"

# COMMAND ----------

display(dbutils.fs.mounts())

# COMMAND ----------

display(dbutils.fs.ls("/mnt/f1storageprodpl/f1-bronze"))

# COMMAND ----------

circuits_schema = StructType([StructField("circuitId", IntegerType(), False),
                              StructField("circuitRef", StringType(), True),
                              StructField("name", StringType(), True), 
                              StructField("location", StringType(), True), 
                              StructField("country", StringType(), True), 
                              StructField("lat", DoubleType(), True), 
                              StructField("lng", DoubleType(), True), 
                              StructField("alt", IntegerType(), True), 
                              StructField("url", StringType(), True)])

# COMMAND ----------

circuits_df = spark.read.format("csv") \
    .option("header", True) \
    .schema(circuits_schema) \
    .load("/mnt/f1storageprodpl/f1-bronze/circuits.csv")
display(circuits_df)

# COMMAND ----------

circuits_selected_df = circuits_df.select(col("circuitId"), col("circuitRef"), col("name"), col("location"), col("country"), col("lat"), col("lng"), col("alt"))

# COMMAND ----------

circuits_df.display()

# COMMAND ----------

circuits_renamed_df = (
    circuits_selected_df.withColumnRenamed("circuitId", "circuit_id")
    .withColumnRenamed("circuitRef", "circuit_ref")
    .withColumnRenamed("lat", "latitude")
    .withColumnRenamed("lng", "longitude")
    .withColumnRenamed("alt", "altitude")
)

# COMMAND ----------

display(circuits_renamed_df)

# COMMAND ----------

circuits_renamed_df.write.mode("overwrite").format("delta").saveAsTable("f1_silver.circuits")
