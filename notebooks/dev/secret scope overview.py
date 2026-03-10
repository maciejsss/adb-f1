# Databricks notebook source
dbutils.secrets.listScopes()

# COMMAND ----------

dbutils.secrets.list(scope = 'kv-ms-dev-pl-scope')

# COMMAND ----------

dbutils.secrets.get(scope = 'kv-ms-dev-pl-scope', key = 'app-ms-connect-client-id')