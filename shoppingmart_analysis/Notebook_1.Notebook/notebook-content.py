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

# Welcome to your new notebook
# Type here in the cell editor to add code!


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df = spark.sql("SELECT * FROM ShoppingMart_BronzeLayer.dbo.HealthcareAdmissions LIMIT 1000")
display(df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
