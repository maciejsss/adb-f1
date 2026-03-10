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
# MAGIC 7. This type connection to key-vauls works only when key-vauls is working in **ACCESS POLICY MODE**
# MAGIC

# COMMAND ----------

display(dbutils.secrets.listScopes())

# COMMAND ----------

display(dbutils.secrets.list("kv-ms-dev-pl-scope"))

# COMMAND ----------

app_ms_clientid = dbutils.secrets.get(scope="kv-ms-dev-pl-scope", key="app-ms-connect-client-id")
app_ms_tenantid = dbutils.secrets.get(scope="kv-ms-dev-pl-scope", key="app-ms-connect-tenant-id")
app_ms_client_secret = dbutils.secrets.get(scope="kv-ms-dev-pl-scope", key="app-ms-connect-client-secret")

storage_account = 'f1storageprodpl'

# COMMAND ----------


spark.conf.set(f"fs.azure.account.auth.type.{storage_account}.dfs.core.windows.net", "OAuth")
spark.conf.set(f"fs.azure.account.oauth.provider.type.{storage_account}.dfs.core.windows.net", "org.apache.hadoop.fs.azurebfs.oauth2.ClientCredsTokenProvider")
spark.conf.set(f"fs.azure.account.oauth2.client.id.{storage_account}.dfs.core.windows.net", app_ms_clientid)
spark.conf.set(f"fs.azure.account.oauth2.client.secret.{storage_account}.dfs.core.windows.net", app_ms_client_secret)
spark.conf.set(f"fs.azure.account.oauth2.client.endpoint.{storage_account}.dfs.core.windows.net", f"https://login.microsoftonline.com/{app_ms_tenantid}/oauth2/token")

# COMMAND ----------

display(dbutils.fs.ls(f"abfss://f1-bronze@{storage_account}.dfs.core.windows.net/"))

# COMMAND ----------

spark.read.csv(f"abfss://f1-bronze@{storage_account}.dfs.core.windows.net/circuits.csv").display()

# COMMAND ----------

