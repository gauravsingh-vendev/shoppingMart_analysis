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

# MARKDOWN ********************

# # Create weekly snapshot

# CELL ********************

# Welcome to your new notebook
# Type here in the cell editor to add code!
from pyspark.sql import functions as F
from datetime import datetime, timedelta

today = datetime.utcnow().date()
week_start = today - timedelta(days=today.weekday())   # Monday of this week
week_end = week_start + timedelta(days=6)              # Sunday of this week
snap_table = "dbo.weekly_snapshot"

# Read current Bronze data
df = spark.read.table("dbo.HealthcareAdmissions")

# One summary row per hospital for this week
snap = (df.groupBy("Hospital")
    .agg(F.count("*").alias("total_admissions"),
         F.sum("Billing Amount").alias("total_billing"),
         F.avg("Billing Amount").alias("avg_billing"),
         F.max("AdmissionID").alias("last_admission_id"))
    .withColumn("week_start", F.lit(week_start))
    .withColumn("week_end", F.lit(week_end))
    .withColumn("snapshot_taken_on", F.lit(today)))

# Replace this week's snapshot if it already exists (re-runs never duplicate)
if spark.catalog.tableExists(snap_table):
    spark.sql(f"DELETE FROM {snap_table} WHERE week_start = '{week_start}'")
    snap.write.format("delta").mode("append").saveAsTable(snap_table)
else:
    snap.write.format("delta").saveAsTable(snap_table)


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# ## Validate weekly snapshot

# CELL ********************

# MAGIC %%sql
# MAGIC SELECT * FROM dbo.weekly_snapshot ORDER BY week_start, Hospital

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# ## See the whole snapshot

# CELL ********************

# MAGIC %%sql
# MAGIC SELECT * FROM dbo.weekly_snapshot ORDER BY week_start, Hospital

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# ## Current week only

# CELL ********************

# MAGIC %%sql
# MAGIC SELECT * FROM dbo.weekly_snapshot
# MAGIC WHERE week_start = date_trunc('week', current_date())
# MAGIC ORDER BY Hospital

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# ## Latest snapshot (safer if the current week returns nothing)

# CELL ********************

# MAGIC %%sql
# MAGIC SELECT * FROM dbo.weekly_snapshot
# MAGIC WHERE week_start = (SELECT MAX(week_start) FROM dbo.weekly_snapshot)
# MAGIC ORDER BY Hospital

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# ## Total per week (shows growth)

# CELL ********************

# MAGIC %%sql
# MAGIC SELECT week_start, week_end,
# MAGIC        SUM(total_admissions)   AS total_admissions,
# MAGIC        SUM(total_billing)      AS total_billing,
# MAGIC        MAX(last_admission_id)  AS last_admission_id,
# MAGIC        MAX(snapshot_taken_on)  AS snapshot_taken_on
# MAGIC FROM dbo.weekly_snapshot
# MAGIC GROUP BY week_start, week_end
# MAGIC ORDER BY week_start

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# ## New admissions added each week

# CELL ********************

# MAGIC %%sql
# MAGIC SELECT week_start, Hospital, total_admissions,
# MAGIC        total_admissions - LAG(total_admissions, 1, 0)
# MAGIC            OVER (PARTITION BY Hospital ORDER BY week_start) AS new_admissions_this_week
# MAGIC FROM dbo.weekly_snapshot
# MAGIC ORDER BY Hospital, week_start

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# ## Duplicate check (should return no rows). Each hospital must appear once per week:

# CELL ********************

# MAGIC %%sql
# MAGIC SELECT week_start, Hospital, COUNT(*) AS cnt
# MAGIC FROM dbo.weekly_snapshot
# MAGIC GROUP BY week_start, Hospital
# MAGIC HAVING COUNT(*) > 1

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# ## Snapshot matches Bronze (both numbers should be equal for the current week):

# CELL ********************

# MAGIC %%sql
# MAGIC SELECT
# MAGIC   (SELECT SUM(total_admissions) FROM dbo.weekly_snapshot
# MAGIC    WHERE week_start = (SELECT MAX(week_start) FROM dbo.weekly_snapshot)) AS snapshot_total,
# MAGIC   (SELECT COUNT(*) FROM dbo.HealthcareAdmissions) AS bronze_total

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }
