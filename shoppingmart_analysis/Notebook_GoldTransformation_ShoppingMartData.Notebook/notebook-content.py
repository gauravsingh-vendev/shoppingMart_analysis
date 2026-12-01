# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "4d3b6030-7332-4397-9005-7291d83dc30b",
# META       "default_lakehouse_name": "ShoppingMart_GoldLayer",
# META       "default_lakehouse_workspace_id": "4c647f72-70d0-482f-b854-ea34f1b43707",
# META       "known_lakehouses": [
# META         {
# META           "id": "4d3b6030-7332-4397-9005-7291d83dc30b"
# META         }
# META       ]
# META     }
# META   }
# META }

# MARKDOWN ********************

# ## GOLD LAYER TRANFROMATIONS & AGGREGATIONS : SHOPPINGMART DATA 

# CELL ********************

from pyspark.sql.functions import*

orders_df=spark.read.parquet("Files/ShoppingMart_Silver_Orders/ShoppingMart_customers_ordersdata")
reviews_df=spark.read.parquet("Files/ShoppingMart_Silver_Reviews/ShoppingMart_review")
social_df=spark.read.parquet("Files/ShoppingMart_Silver_social/ShoppingMart_social")
weblogs_df=spark.read.parquet("Files/ShoppingMart_Silver_weblogs/ShoppingMart_weblogs")
display(weblogs_df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

#KPI1 :  Aggregates web log data to measure engagement per user on each page and action.
# weblogs_df=spark.read.parquet("Files/ShoppingMart_Silver_weblogs/ShoppingMart_weblogs")
weblogs_df=weblogs_df.groupBy("user_id","page","action").count()
weblogs_df.write.mode("overwrite").parquet("Files/ShoppingMart_Gold_weblogs/ShoppingMart_weblogs")
display(weblogs_df)


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# KPI2 : Aggregates unstrctured social medial data to track sentiment trennds across differnent platforms.
# social_df=spark.read.parquet("Files/ShoppingMart_Silver_social/ShoppingMart_social")
social_df=social_df.groupBy("platform","sentiment").count()
social_df.write.mode("overwrite").parquet("Files/ShoppingMart_Gold_social/ShoppingMart_social")

# display(social_df)


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# KPI3 :  Aggregates product reviews to claulate the average rating per product.
#reviews_df=spark.read.parquet("Files/ShoppingMart_Silver_Reviews/ShoppingMart_review")
reviews_df=reviews_df.groupBy("product_id").agg(avg("rating").alias("AvgRating"))
reviews_df.write.mode("overwrite").parquet("Files/ShoppingMart_Gold_Reviews/ShoppingMart_review")

# display(reviews_df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

orders_df.write.mode("overwrite").parquet("Files/ShoppingMart_Gold_Orders/ShoppingMart_customers_ordersdata")


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
