# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "bc3f5332-73d3-46ee-8a91-2cec678d4eb6",
# META       "default_lakehouse_name": "ShoppingMart_BronzeLayer",
# META       "default_lakehouse_workspace_id": "4c647f72-70d0-482f-b854-ea34f1b43707",
# META       "known_lakehouses": [
# META         {
# META           "id": "bc3f5332-73d3-46ee-8a91-2cec678d4eb6"
# META         }
# META       ]
# META     }
# META   }
# META }

# CELL ********************


%%sql
TRUNCATE TABLE dbo.HealthcareAdmissions

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC SELECT COUNT(*) FROM dbo.HealthcareAdmissions

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

   %%sql
   DELETE FROM dbo.HealthcareAdmissions

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC SELECT COUNT(*) AS total_rows,
# MAGIC        MIN(AdmissionID) AS first_id,
# MAGIC        MAX(AdmissionID) AS last_id
# MAGIC FROM dbo.HealthcareAdmissions

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC SELECT * FROM dbo.daily_snapshot ORDER BY snapshot_date, Hospital

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }
