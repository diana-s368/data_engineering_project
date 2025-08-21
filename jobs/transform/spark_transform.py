from pyspark.sql import SparkSession

def run_spark_transform():
    spark = SparkSession.builder.appName("etl-transform").getOrCreate()
    print("Transforming data with PySpark...")
    spark.stop()
