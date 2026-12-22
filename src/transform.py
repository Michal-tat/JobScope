from pyspark.sql import SparkSession
from pyspark.sql.functions import col, date_format
import os

user = os.getenv("POSTGRES_USER")
password = os.getenv("POSTGRES_PASSWORD")
db_name = os.getenv("POSTGRES_DB")
host = os.getenv("POSTGRES_HOST")
port = os.getenv("POSTGRES_PORT")

spark = (
    SparkSession.builder
    .appName("silver_to_gold")
    .getOrCreate()
)

# read from postgres
data = (
    spark.read.format("jdbc")
    .option("url", f"jdbc:postgresql://{host}:{port}/{db_name}")
    .option("dbtable", "silver.jobs")
    .option("user", user)
    .option("password", password)
    .option("driver", "org.postgresql.Driver")
    .load()
)
data.show(5)

# transformations using pyspark
df_time_format = data.withColumn("first_seen_at", date_format("first_seen_at", 'dd-MM-yyyy'))
df_gold = df_time_format.dropna()

print("transforming complete")
df_gold.show(5)

# load to postgres
df_gold.write.format("jdbc")\
    .option("url", f"jdbc:postgresql://{host}:{port}/{db_name}") \
    .option("driver", "org.postgresql.Driver").option("dbtable", "gold.jobs_analysis") \
    .option("user", user) \
    .option("password", password).mode("overwrite").save()
print("data loaded into database")
