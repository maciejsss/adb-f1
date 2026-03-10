# Databricks notebook source
df = spark.read.format("delta").load("/mnt/f1storageprodpl/f1-silver/circuits")

# COMMAND ----------

from pyspark.sql.functions import concat

display(circuits_df.withColumn(
    'adres', concat(circuits_df.country, circuits_df.location)
))

# COMMAND ----------

display(
    circuits_df \
        .select(
            concat(circuits_df.country, circuits_df.location).alias("adres")
        ) \
        .filter(
        concat(circuits_df.country, circuits_df.location) == "GermanyBerlin"
        )
)

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from f1_bronze.circuits

# COMMAND ----------

from pyspark.sql import SparkSession
from pyspark.sql.functions import udf
from pyspark.sql.types import IntegerType

# Inicjalizacja sparka i przykładowy DataFrame
spark = SparkSession.builder.getOrCreate()
df = spark.createDataFrame([(1,), (2,), (3,)], ["liczba"])

# Definicja funkcji lambda jako UDF (User Defined Function)
dodaj_10 = udf(lambda x: x + 10, IntegerType())

# Dodanie nowej kolumny z użyciem funkcji lambda
df_nowe = df.withColumn("liczba_plus_10", dodaj_10(df["liczba"]))

display(df_nowe)

# COMMAND ----------

circuits_df = spark.read.format("delta").load("/mnt/f1storageprodpl/f1-silver/circuits")

# COMMAND ----------

display(circuits_df.head(5))

# COMMAND ----------

import pyspark.sql.functions as F

# COMMAND ----------

circuits_df.select(F.max(circuits_df.circuit_id).alias("max_circuit_id")).show()

# COMMAND ----------

circuits_df.count()

# COMMAND ----------

