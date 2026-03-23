from pyspark import pipelines as dp
from pyspark.sql.functions import current_timestamp, col

schema_location_base = spark.conf.get("schema_location_base")


@dp.table(
    name="bronze_raw_orders",
    comment="Raw order data ingested from ADLS flat files",
    cluster_by=["order_date"],
)
def bronze_raw_orders():
    return (
        spark.readStream.format("cloudFiles")
        .option("cloudFiles.format", "csv")
        .option("header", "true")
        .option("cloudFiles.schemaLocation", f"{schema_location_base}/bronze_raw_orders")
        .option(
            "cloudFiles.schemaHints",
            "order_id STRING, customer_id STRING, product STRING, quantity INT, amount DECIMAL(10,2), order_date DATE",
        )
        .load(spark.conf.get("adls_path"))
        .withColumn("_ingested_at", current_timestamp())
        .withColumn("_source_file", col("_metadata.file_path"))
        .withColumn("_file_modified_at", col("_metadata.file_modification_time"))
    )
