# ADLS Ingestion Pipeline

A Databricks Asset Bundle that ingests flat files from Azure Data Lake Storage (ADLS) Gen2 into a medallion architecture using Auto Loader and Spark Declarative Pipelines.

## Project Structure

```
├── databricks.yml                        # Bundle configuration with dev/staging/prod targets
├── resources/
│   └── adls_ingestion_etl.pipeline.yml   # Pipeline resource definition
└── src/
    ├── bronze_raw_orders.py              # Auto Loader ingestion from ADLS
    ├── silver_cleaned_orders.py          # Data quality constraints
    └── gold_daily_summary.py             # Daily aggregated metrics
```

## Pipeline Overview

| Layer | Table | Type | Description |
|-------|-------|------|-------------|
| Bronze | `bronze_raw_orders` | Streaming Table | Ingests raw CSV files from ADLS using Auto Loader (`cloudFiles`) |
| Silver | `silver_cleaned_orders` | Streaming Table | Applies data quality expectations (non-null order IDs, positive amounts) |
| Gold | `gold_daily_summary` | Materialized View | Aggregates daily order metrics (revenue, order count, avg order value) |

## Getting Started

### Prerequisites

- [Databricks CLI](https://docs.databricks.com/aws/en/dev-tools/cli/install) installed and configured
- A Databricks workspace with Unity Catalog enabled
- An ADLS Gen2 storage account with an external location or storage credential configured

### Configure

Update `databricks.yml` with your workspace host, profile, and ADLS path:

```yaml
variables:
  adls_path: "abfss://container@storageaccount.dfs.core.windows.net/path"
```

### Deploy and Run

```bash
# Validate the bundle
databricks bundle validate

# Deploy to dev
databricks bundle deploy -t dev

# Run the pipeline
databricks bundle run -t dev adls_ingestion_etl
```

## Best Practices and References

### Databricks Asset Bundles
- [What are Databricks Asset Bundles?](https://docs.databricks.com/aws/en/dev-tools/bundles/)
- [Bundle Configuration Reference](https://docs.databricks.com/aws/en/dev-tools/bundles/settings)
- [Develop Pipelines with Bundles](https://docs.databricks.com/aws/en/dev-tools/bundles/pipelines-tutorial)

### Auto Loader and ADLS Ingestion
- [What is Auto Loader?](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/)
- [Auto Loader Options Reference](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/options)
- [Configure Auto Loader for Production](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/production)
- [File Notification Mode](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/file-notification-mode) — recommended for high-volume ingestion over the default directory listing mode

### Spark Declarative Pipelines 
- [Spark Declarative Pipelines Overview](https://docs.databricks.com/aws/en/ldp/)