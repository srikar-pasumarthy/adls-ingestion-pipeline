from pyspark import pipelines as dp


@dp.table(
    name="silver_cleaned_orders",
    comment="Cleaned orders with data quality constraints applied",
    cluster_by=["order_date"],
)
@dp.expect_or_drop("valid_order_id", "order_id IS NOT NULL")
@dp.expect_or_drop("valid_amount", "amount > 0")
def silver_cleaned_orders():
    return spark.readStream.table("bronze_raw_orders").select(
        "order_id",
        "customer_id",
        "product",
        "quantity",
        "amount",
        "order_date",
        "_ingested_at",
        "_source_file",
    )
