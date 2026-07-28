"""
Project     : Energy Analytics Platform
Notebook    : Power Generation Pipeline
Description : Process and analyze power generation data.
Author      : Celebal Technologies
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    col,
    sum,
    avg,
    round,
    current_timestamp
)

spark = SparkSession.builder.appName(
    "PowerGenerationPipeline"
).getOrCreate()


def load_power_generation():
    """
    Load power generation data from Databricks.
    """
    return spark.table(
        "eagleeyelakebase_uc.energy.power_generation"
    )


def calculate_generation_metrics(df):
    """
    Calculate plant-wise generation metrics.
    """
    return (
        df.groupBy("plant_id")
          .agg(
              sum("energy_generated_mwh").alias("total_generation"),
              sum("fuel_consumed_tons").alias("fuel_consumed"),
              round(
                  avg("efficiency_percentage"),
                  2
              ).alias("average_efficiency")
          )
    )


def save_metrics(df):
    """
    Save aggregated metrics.
    """
    (
        df.withColumn(
            "load_timestamp",
            current_timestamp()
        )
        .write
        .mode("overwrite")
        .saveAsTable(
            "eagleeyelakebase_uc.energy.power_generation_summary"
        )
    )


def main():
    """
    Execute pipeline.
    """
    try:
        generation_df = load_power_generation()

        summary_df = calculate_generation_metrics(
            generation_df
        )

        save_metrics(summary_df)

        print("Pipeline executed successfully.")

    except Exception as error:
        print(f"Pipeline failed : {error}")


if __name__ == "__main__":
    main()