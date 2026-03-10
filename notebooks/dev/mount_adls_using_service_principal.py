# Databricks notebook source
# MAGIC %md
# MAGIC #### Steps:
# MAGIC 1. Register Azure AD application / service principal
# MAGIC 2. Generate a secret for the app
# MAGIC 3. Set Spark Config with client_id, tenant_id, secret
# MAGIC 4. Assign role "Storage Blob Data Contributor" to the Data Lake
# MAGIC 5. Create key vault, add secret
# MAGIC 6. Create databricks secret scope => go to Databricks main page and add to url "#secrets/createScope", that transfer you to page where you create a secret scope
# MAGIC       - copy Vault URL and Resource ID to configuration
# MAGIC
# MAGIC **7. Cluster needs to run in a Single or No isolation access modes to use "mount" method**

# COMMAND ----------

app_ms_clientid = dbutils.secrets.get(scope="kv-ms-dev-pl-scope", key="app-ms-connect-client-id")
app_ms_tenantid = dbutils.secrets.get(scope="kv-ms-dev-pl-scope", key="app-ms-connect-tenant-id")
app_ms_client_secret = dbutils.secrets.get(scope="kv-ms-dev-pl-scope", key="app-ms-connect-client-secret")

storage_account = 'f1storageprodpl'

# COMMAND ----------


configs = {"fs.azure.account.auth.type": "OAuth",
          "fs.azure.account.oauth.provider.type": "org.apache.hadoop.fs.azurebfs.oauth2.ClientCredsTokenProvider",
          "fs.azure.account.oauth2.client.id": app_ms_clientid,
          "fs.azure.account.oauth2.client.secret": app_ms_client_secret,
          "fs.azure.account.oauth2.client.endpoint": f"https://login.microsoftonline.com/{app_ms_tenantid}/oauth2/token"}


# COMMAND ----------

storage_account = 'f1storageprodpl'
container = "f1-dev"

# COMMAND ----------


dbutils.fs.mount(
  source = f"abfss://{container}@{storage_account}.dfs.core.windows.net/",
  mount_point = f"/mnt/{storage_account}/{container}",
  extra_configs = configs
)

# COMMAND ----------

display(dbutils.fs.ls(f"/mnt/{storage_account}/{container}"))

# COMMAND ----------

spark.read.csv(f"/mnt/{storage_account}/{container}").display()

# COMMAND ----------

display(dbutils.fs.mounts())

# COMMAND ----------

dbutils.fs.unmount(f"/mnt/{storage_account}/{container}")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Mounting multiple containers

# COMMAND ----------

countainers = ["f1-bronze", "f1-silver", "f1-gold","f1-dev"]

for container in countainers:
  dbutils.fs.mount(
  source = f"abfss://{container}@{storage_account}.dfs.core.windows.net/",
  mount_point = f"/mnt/{storage_account}/{container}",
  extra_configs = configs
  )

# COMMAND ----------

display(dbutils.fs.mounts())