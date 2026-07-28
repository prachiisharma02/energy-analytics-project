"""
Project     : Energy Analytics Platform
Notebook    : Equipment Monitoring
Description : Monitor equipment health and identify critical assets.
Author      : Celebal Technologies
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    col,
    count,
    when,
    current_timestamp
)

spark = SparkSession.builder.appName(
    "EquipmentMonitoring"
).getOrCreate()


def load_equipment_data():
    """
    Load equipment monitoring table.
    """
    return spark.table(
        "eagleeyelakebase_uc.energy.equipment_monitoring"
    )


def equipment_health_summary(df):
    """
    Calculate equipment health summary.
    """
    return (
        df.groupBy("health_status")
          .agg(
              count("*").alias("equipment_count")
          )
    )


def identify_critical_equipment(df):
    """
    Identify critical equipment.
    """
    return (
        df.filter(
            col("health_status") == "Critical"
        )
        .withColumn(
            "priority",
            when(
                col("health_status") == "Critical",
                "Immediate Action"
            ).otherwise("Monitor")
        )
    )


def save_report(df):
    """
    Save critical equipment report.
    """
    (
        df.withColumn(
            "report_timestamp",
            current_timestamp()
        )
        .write
        .mode("overwrite")
        .saveAsTable(
            "eagleeyelakebase_uc.energy.critical_equipment_report"
        )
    )


def main():

    try:

        equipment_df = load_equipment_data()

        summary_df = equipment_health_summary(
            equipment_df
        )

        critical_df = identify_critical_equipment(
            equipment_df
        )

        save_report(critical_df)

        summary_df.show()

        print("Equipment monitoring completed.")

    except Exception as error:

        print(f"Execution failed : {error}")


if __name__ == "__main__":
    main()