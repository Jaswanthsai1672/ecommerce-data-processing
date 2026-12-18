
from pyspark.sql import SparkSession

# Create SparkSession
spark = (
    SparkSession.builder
    .appName("ECommerceDataProcessing")
    .master("local[2]")
    .config("spark.driver.memory", "512m")
    .getOrCreate()
)

print("Spark started successfully!")
print("Spark Version:", spark.version)

# Stop Spark
spark.stop()
