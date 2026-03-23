from pyspark import pipelines as dp
from pyspark.sql import functions as F


@dp.table(
    name="gold_daily_summary",
    comment="Daily aggregated order metrics",
    cluster_by=["order_date"],
)
def gold_daily_summary():
    return (
        spark.read.table("silver_cleaned_orders")
        .groupBy("order_date")
        .agg(
            F.countDistinct("customer_id").alias("unique_customers"),
            F.count("*").alias("total_orders"),
            F.sum("quantity").alias("total_units"),
            F.sum("amount").alias("total_revenue"),
            F.round(F.avg("amount"), 2).alias("avg_order_value"),
        )
    )
