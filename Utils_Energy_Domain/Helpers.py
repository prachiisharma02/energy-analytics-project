"""
Project     : Energy Analytics Platform
Module      : Helper Utilities
Description : Common helper functions used across notebooks.
Author      : Celebal Technologies
"""

from datetime import datetime
import logging


def get_logger(name: str) -> logging.Logger:
    """
    Create and return a logger instance.
    """
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s"
    )
    return logging.getLogger(name)


def current_timestamp() -> str:
    """
    Return the current timestamp.
    """
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def print_header(title: str) -> None:
    """
    Print a formatted section header.
    """
    print("=" * 60)
    print(title)
    print("=" * 60)


def calculate_percentage(part: float, total: float) -> float:
    """
    Calculate percentage safely.
    """
    if total == 0:
        return 0.0

    return round((part / total) * 100, 2)


def format_currency(amount: float) -> str:
    """
    Format a numeric value as currency.
    """
    return f"${amount:,.2f}"


def execution_message(module_name: str) -> str:
    """
    Return execution success message.
    """
    return f"{module_name} executed successfully."


if __name__ == "__main__":

    logger = get_logger("EnergyAnalytics")

    logger.info(execution_message("Helper Module"))

    print(current_timestamp())