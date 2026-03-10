# Databricks notebook source
display(dbutils.fs.mounts())

# COMMAND ----------

display(dbutils.fs.ls("/mnt/f1storageprodpl/f1-bronze"))

# COMMAND ----------

display(dbutils.fs.ls(f"abfss://f1-bronze@f1storageprodpl.dfs.core.windows.net/"))