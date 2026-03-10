# Databricks notebook source
# Get secrets from key vault

app_ms_clientid = dbutils.secrets.get(scope="kv-ms-dev-pl-scope", key="app-ms-connect-client-id")
app_ms_tenantid = dbutils.secrets.get(scope="kv-ms-dev-pl-scope", key="app-ms-connect-tenant-id")
app_ms_client_secret = dbutils.secrets.get(scope="kv-ms-dev-pl-scope", key="app-ms-connect-client-secret")


# COMMAND ----------

#configs

configs = {"fs.azure.account.auth.type": "OAuth",
          "fs.azure.account.oauth.provider.type": "org.apache.hadoop.fs.azurebfs.oauth2.ClientCredsTokenProvider",
          "fs.azure.account.oauth2.client.id": app_ms_clientid,
          "fs.azure.account.oauth2.client.secret": app_ms_client_secret,
          "fs.azure.account.oauth2.client.endpoint": f"https://login.microsoftonline.com/{app_ms_tenantid}/oauth2/token"}

# COMMAND ----------

storage_account = 'f1storageprodpl'
countainers = ["f1-bronze", "f1-silver", "f1-gold","f1-dev"]

for container in countainers:
  dbutils.fs.unmount(f"/mnt/{storage_account}/{container}")

# COMMAND ----------

# Mount ADLS

for container in countainers:
  dbutils.fs.mount(
  source = f"abfss://{container}@{storage_account}.dfs.core.windows.net/",
  mount_point = f"/mnt/{storage_account}/{container}",
  extra_configs = configs
  )