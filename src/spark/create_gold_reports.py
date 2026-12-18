
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum, count, date_format

spark = (
    SparkSession.builder
    .appName("ECommerceGoldReports")
    .master("local[2]")
    .config("spark.driver.memory", "512m")
    .getOrCreate()
)

# Step 1: Read Silver Parquet data
silver_df = spark.read.parquet("data/silver/spark_silver_orders")

# Step 2: Select Delivered orders
delivered_df = silver_df.filter(
    col("status") == "Delivered"
)

# Step 3: City-wise revenue
city_report = (
    delivered_df
    .groupBy("city")
    .agg(
        sum("total_amount").alias("total_revenue"),
        count("order_id").alias("total_orders")
    )
)

print("City-wise Revenue:")
city_report.show()

# Step 4: Product-wise revenue
product_report = (
    delivered_df
    .groupBy("product_id")
    .agg(
        sum("total_amount").alias("total_revenue"),
        count("order_id").alias("total_orders")
    )
)

print("Product-wise Revenue:")
product_report.show()

# Step 5: Monthly revenue
monthly_report = (
    delivered_df
    .withColumn(
        "month",
        date_format(col("order_date"), "yyyy-MM")
    )
    .groupBy("month")
    .agg(
        sum("total_amount").alias("total_revenue"),
        count("order_id").alias("total_orders")
    )
)

print("Monthly Revenue:")
monthly_report.show()

# Step 6: Save Gold reports as Parquet
city_report.write.mode("overwrite").parquet(
    "data/gold/spark_city_revenue"
)

product_report.write.mode("overwrite").parquet(
    "data/gold/spark_product_revenue"
)

monthly_report.write.mode("overwrite").parquet(
    "data/gold/spark_monthly_revenue"
)

print("All Spark Gold reports saved successfully!")

spark.stop()
