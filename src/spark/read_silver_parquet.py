from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("ReadSilverParquet")
    .master("local[2]")
    .config("spark.driver.memory", "512m")
    .getOrCreate()
)

# Read saved Silver Parquet data
df = spark.read.parquet("data/silver/k8s_spark_silver_orders")

print("Silver Parquet Data:")
df.show()

print("Total Silver Records:", df.count())

print("Silver Data Schema:")
df.printSchema()

spark.stop()

