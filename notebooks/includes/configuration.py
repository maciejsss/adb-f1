# Databricks notebook source


from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DataType, FloatType, DoubleType
from pyspark.sql.functions import col, lit, current_timestamp, concat, to_timestamp, count, sum, avg, max, min, countDistinct, desc, rank, when, row_number
from pyspark.sql.window import Window
from delta.tables import DeltaTable

# COMMAND ----------

bronze_folder_path = '/mnt/f1storageprodpl/f1-bronze'
silver_folder_path = '/mnt/f1storageprodpl/f1-silver'
gold_folder_path = '/mnt/f1storageprodpl/f1-gold'
dev_folder_path = '/mnt/f1storageprodpl/f1-dev'
storage_account = 'f1storageprodpl'