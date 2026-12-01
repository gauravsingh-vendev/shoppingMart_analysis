# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "d6ddb2d0-5a79-49cf-a33c-4802770a7c19",
# META       "default_lakehouse_name": "ShoppingMart_SilverLayer",
# META       "default_lakehouse_workspace_id": "4c647f72-70d0-482f-b854-ea34f1b43707",
# META       "known_lakehouses": [
# META         {
# META           "id": "bc3f5332-73d3-46ee-8a91-2cec678d4eb6"
# META         },
# META         {
# META           "id": "d6ddb2d0-5a79-49cf-a33c-4802770a7c19"
# META         }
# META       ]
# META     }
# META   }
# META }

# MARKDOWN ********************

# # Silver Layer Notebook : Data Cleaning & Integration
# 


# MARKDOWN ********************

# ### Load Bronze Data

# CELL ********************

from pyspark.sql.functions import*
df_customers = spark.read.format("csv").option("header","true").load("Files/ShoppingMart_Bronze_Customers/ShoppingMart_customers.csv")
df_orders = spark.read.format("csv").option("header","true").load("Files/ShoppingMart_Bronze_Orders/ShoppingMart_orders.csv")
df_prodcuts= spark.read.format("csv").option("header","true").load("Files/ShoppingMart_Bronze_Products/ShoppingMart_products.csv")
df_reviews= spark.read.json("Files/ShoppingMart_Bronze_Reviews/ShoppingMart_review.json")
df_social=spark.read.json("Files/ShoppingMart_Bronze_Social_Media/ShoppingMart_social_media.json")
df_weblogs=spark.read.json("Files/ShoppingMart_Bronze_Web_Logs/ShoppingMart_web_logs.json")

display(df_weblogs)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from pyspark.sql.functions import col, to_date

df_orders = df_orders.dropna(subset = ["OrderID", "CustomerID", "ProductID", "OrderDate", "TotalAmount"])
df_orders = df_orders.withColumn("OrderDate", to_date(col("OrderDate")))


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# ## JOIN WITH PRODUCT AND CUSTOMERS

# CELL ********************

df_orders = df_orders \
         .join (df_customers,on = 'CustomerID',how = 'inner')\
         .join(df_prodcuts,on = 'ProductID',how = 'inner')


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# ####  WRITE DATA SILVER LAYER

# CELL ********************

df_orders.write.mode("overwrite").parquet("Files/ShoppingMart_Silver_Orders/ShoppingMart_customers_ordersdata")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_reviews.write.mode("overwrite").parquet("Files/ShoppingMart_Silver_Reviews/ShoppingMart_review")
df_weblogs.write.mode("overwrite").parquet("Files/ShoppingMart_Silver_weblogs/ShoppingMart_weblogs")
df_social.write.mode("overwrite").parquet("Files/ShoppingMart_Silver_social/ShoppingMart_social")



# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
