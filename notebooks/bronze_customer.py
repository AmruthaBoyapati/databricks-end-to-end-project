from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("BronzeCustomer").getOrCreate()

data = [
    (1, "Alice"),
    (2, "Bob"),
    (3, "Charlie"),
    (4, "David"),
    (5, "Eve"),
    (6, "Frank")
]
df = spark.createDataFrame(data, ["customer_id", "customer_name"])

df.show()