
import os
import sys

os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum

spark = (
    SparkSession.builder
    .appName("ECommerceOrdersProcessing")
    .master("local[2]")
    .config("spark.driver.memory", "512m")
    .getOrCreate()
)

# Step 1: Read raw CSV
df = (
    spark.read
    .option("header", "true")
    .option("inferSchema", "true")
    .csv("data/raw/orders.csv")
)

print("Original Records:", df.count())

# Step 2: Remove duplicate orders
df = df.dropDuplicates(["order_id"])

print("After Removing Duplicates:", df.count())

# Step 3: Remove invalid records
clean_df = df.filter(
    col("customer_id").isNotNull() &
    (col("price") > 0) &
    (col("quantity") > 0)
)

print("After Data Cleaning:", clean_df.count())

# Step 4: Calculate total amount
clean_df = clean_df.withColumn(
    "total_amount",
    col("price") * col("quantity")
)

print("Cleaned Orders:")
clean_df.show()

# Step 5: Select delivered orders
delivered_df = clean_df.filter(
    col("status") == "Delivered"
)

print("Delivered Orders:")
delivered_df.show()

# Step 6: Calculate city-wise revenue
city_revenue = (
    delivered_df
    .groupBy("city")
    .agg(sum("total_amount").alias("total_revenue"))
)

print("City-wise Delivered Revenue:")
city_revenue.show()

print(
    "Total Delivered Revenue:",
    delivered_df.agg(sum("total_amount")).collect()[0][0]
)

# Step 7: Save cleaned data in Silver layer as Parquet
output_path = "data/silver/spark_silver_orders"

clean_df.write \
    .mode("overwrite") \
    .parquet(output_path)

print("Spark Silver data saved successfully!")
print("Output location:", output_path)

spark.stop()
