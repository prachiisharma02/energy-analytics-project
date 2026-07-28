"""
Project     : Energy Analytics Platform
Module      : Validation Utilities
Description : Validation functions for data quality checks.
Author      : Celebal Technologies
"""

from pyspark.sql.functions import col


def validate_nulls(df, columns):
    """
    Count null values for specified columns.
    """
    result = {}

    for column_name in columns:
        result[column_name] = (
            df.filter(col(column_name).isNull()).count()
        )

    return result


def validate_duplicates(df, primary_key):
    """
    Count duplicate records.
    """
    duplicate_count = (
        df.groupBy(primary_key)
        .count()
        .filter(col("count") > 1)
        .count()
    )

    return duplicate_count


def validate_record_count(df):
    """
    Return total number of records.
    """
    return df.count()


def validate_required_columns(df, required_columns):
    """
    Verify required columns exist.
    """
    available_columns = set(df.columns)

    missing_columns = [
        column
        for column in required_columns
        if column not in available_columns
    ]

    return missing_columns


def validation_summary(df, primary_key, required_columns):
    """
    Execute all validation checks.
    """
    return {
        "record_count": validate_record_count(df),
        "duplicate_records": validate_duplicates(
            df,
            primary_key
        ),
        "missing_columns": validate_required_columns(
            df,
            required_columns
        )
    }