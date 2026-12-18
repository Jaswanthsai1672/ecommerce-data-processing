
import os
import sys

os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum

spark = (
    SparkSession.builder
    .appName("ECommerceDataFrameOperations")
    .master("local[2]")
    .config("spark.driver.memory", "512m")
    .getOrCreate()
)

data = [
    (101, "Laptop", 50000, 1),
    (102, "Mobile", 20000, 2),
    (103, "Keyboard", 1500, 3),
    (104, "Mouse", 500, 4)
]

columns = ["order_id", "product", "price", "quantity"]

df = spark.createDataFrame(data, columns)

print("Original Data:")
df.show()

print("Orders where price is greater than 1000:")
df.filter(col("price") > 1000).show()

print("Add total_amount column:")
df = df.withColumn("total_amount", col("price") * col("quantity"))
df.show()

print("Total Revenue:")
df.select(sum("total_amount")).show()

spark.stop()
