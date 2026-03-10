# Databricks notebook source
# MAGIC %run "../includes/configuration"

# COMMAND ----------

# MAGIC %sql 
# MAGIC CREATE DATABASE IF NOT EXISTS f1_bronze
# MAGIC LOCATION '/mnt/f1storageprodpl/f1-silver'

# COMMAND ----------

# MAGIC %sql
# MAGIC drop table if exists f1_bronze.circuits;
# MAGIC create table f1_bronze.circuits (
# MAGIC   circuitId INT,
# MAGIC   circuitRef STRING,
# MAGIC   name STRING,
# MAGIC   location STRING,
# MAGIC   country STRING,
# MAGIC   lat DOUBLE,
# MAGIC   long DOUBLE,
# MAGIC   altitude INT,
# MAGIC   url STRING
# MAGIC )
# MAGIC USING csv
# MAGIC OPTIONS (path '/mnt/f1storageprodpl/f1-bronze/circuits.csv', header 'true')
# MAGIC      

# COMMAND ----------

# MAGIC %sql
# MAGIC drop table if exists f1_bronze.races;
# MAGIC create table f1_bronze.races (
# MAGIC   raceId INT, 
# MAGIC   year INT, 
# MAGIC   round INT, 
# MAGIC   circuitId INT, 
# MAGIC   name STRING, 
# MAGIC   date STRING, 
# MAGIC   time STRING, 
# MAGIC   url STRING
# MAGIC ) 
# MAGIC USING csv
# MAGIC OPTIONS (path '/mnt/f1storageprodpl/f1-bronze/races.csv', header 'true')

# COMMAND ----------

# MAGIC %sql
# MAGIC drop table if exists f1_bronze.constructors;
# MAGIC create table f1_bronze.constructors (
# MAGIC   constructorId INT,
# MAGIC   constructorRef STRING,
# MAGIC   name STRING,
# MAGIC   nationality STRING,
# MAGIC   url STRING
# MAGIC ) 
# MAGIC USING json
# MAGIC OPTIONS (path "/mnt/f1storageprodpl/f1-bronze/constructors.json", header "true")

# COMMAND ----------

# MAGIC %sql
# MAGIC drop table if exists f1_bronze.drivers;
# MAGIC create table f1_bronze.drivers (
# MAGIC   driverId INT,
# MAGIC   driverRef STRING,
# MAGIC   number STRING,
# MAGIC   code STRING,
# MAGIC   name STRUCT<first_name STRING, last_name STRING>,
# MAGIC   dob STRING,
# MAGIC   nationality STRING,
# MAGIC   url STRING
# MAGIC ) 
# MAGIC USING json
# MAGIC OPTIONS (path "/mnt/f1storageprodpl/f1-bronze/drivers.json", header "true")

# COMMAND ----------

# MAGIC %sql
# MAGIC drop table if exists f1_bronze.results;
# MAGIC create table f1_bronze.results (
# MAGIC   resultId INT,
# MAGIC   raceId INT,
# MAGIC   driverId INT,
# MAGIC   constructorId INT,
# MAGIC   number INT,
# MAGIC   grid INT,
# MAGIC   position INT,
# MAGIC   positionOrder INT,
# MAGIC   positionText STRING,
# MAGIC   points FLOAT,
# MAGIC   laps INT,
# MAGIC   time STRING,
# MAGIC   milliseconds INT,
# MAGIC   fastestLap INT,
# MAGIC   rank INT,
# MAGIC   fastestLapSpeed FLOAT,
# MAGIC   fastestLapTime STRING,
# MAGIC   statusId INT
# MAGIC ) 
# MAGIC USING json
# MAGIC OPTIONS (path "/mnt/f1storageprodpl/f1-bronze/results.json", header "true")

# COMMAND ----------

# MAGIC %sql
# MAGIC drop table if exists f1_bronze.pit_stops;
# MAGIC create table f1_bronze.pit_stops (
# MAGIC     driverId INT,
# MAGIC     raceId INT,
# MAGIC     stop INT,
# MAGIC     lap INT,
# MAGIC     time STRING,
# MAGIC     duration STRING,
# MAGIC     milliseconds INT
# MAGIC ) 
# MAGIC USING json
# MAGIC OPTIONS (path "/mnt/f1storageprodpl/f1-bronze/pit_stops.json", header "true", multiline "true")

# COMMAND ----------

# MAGIC %sql
# MAGIC drop table if exists f1_bronze.lap_times;
# MAGIC create table f1_bronze.lap_times  (
# MAGIC     raceId INT,
# MAGIC     driverId INT,
# MAGIC     lap INT,
# MAGIC     position INT,
# MAGIC     time STRING,
# MAGIC     milliseconds INT
# MAGIC ) 
# MAGIC USING csv
# MAGIC OPTIONS (path "/mnt/f1storageprodpl/f1-bronze/lap_times")

# COMMAND ----------

# MAGIC %sql
# MAGIC drop table if exists f1_bronze.qualifying;
# MAGIC create table f1_bronze.qualifying  (
# MAGIC     qualifyId INT,
# MAGIC     raceId INT,
# MAGIC     driverId INT,
# MAGIC     constructorId INT,
# MAGIC     number INT,
# MAGIC     position INT,
# MAGIC     q1 STRING,
# MAGIC     q2 STRING,
# MAGIC     q3 STRING
# MAGIC ) 
# MAGIC USING json
# MAGIC OPTIONS (path "/mnt/f1storageprodpl/f1-bronze/qualifying", multiline "true")