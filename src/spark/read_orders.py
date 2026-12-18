
import os
import sys

os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("ECommerceOrdersCSV")
    .master("local[2]")
    .config("spark.driver.memory", "512m")
    .getOrCreate()
)

# Read actual E-Commerce CSV file
df = (
    spark.read
    .option("header", "true")
    .option("inferSchema", "true")
    .csv("data/raw/orders.csv")
)

print("E-Commerce Orders Data:")
df.show()

print("Total Orders:", df.count())

print("Column Names:")
print(df.columns)

print("Data Types:")
df.printSchema()

spark.stop()
