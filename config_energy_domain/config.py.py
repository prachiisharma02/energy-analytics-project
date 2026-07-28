"""
Configuration Module

Project : Energy Analytics Platform
Description : Central configuration settings for the project.
"""

from pathlib import Path

# ==============================================================================
# Project Information
# ==============================================================================

PROJECT_NAME = "Energy Analytics Platform"
PROJECT_VERSION = "1.0.0"
PROJECT_OWNER = "Celebal Technologies"

# ==============================================================================
# Databricks Configuration
# ==============================================================================

CATALOG_NAME = "eagleeyelakebase_uc"
SCHEMA_NAME = "energy"

# ==============================================================================
# Repository Information
# ==============================================================================

REPOSITORY_NAME = "energy-analytics-platform"
DEFAULT_BRANCH = "main"

# ==============================================================================
# Directory Configuration
# ==============================================================================

BASE_DIRECTORY = Path(__file__).resolve().parent.parent

SQL_DIRECTORY = BASE_DIRECTORY / "sql"
NOTEBOOK_DIRECTORY = BASE_DIRECTORY / "notebooks"
UTILITY_DIRECTORY = BASE_DIRECTORY / "utils"

# ==============================================================================
# Logging Configuration
# ==============================================================================

LOG_LEVEL = "INFO"

LOG_FORMAT = (
    "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)

# ==============================================================================
# Code Inspector Configuration
# ==============================================================================

ENABLE_SQL_SCAN = True
ENABLE_PYTHON_SCAN = True
ENABLE_SECURITY_SCAN = True
ENABLE_DOCUMENTATION_SCAN = True

QUALITY_SCORE_THRESHOLD = 80

# ==============================================================================
# Report Configuration
# ==============================================================================

REPORT_FORMAT = "PDF"
REPORT_RETENTION_DAYS = 30

# ==============================================================================
# Dashboard Configuration
# ==============================================================================

DASHBOARD_NAME = "Energy Analytics Dashboard"

REFRESH_INTERVAL_MINUTES = 30