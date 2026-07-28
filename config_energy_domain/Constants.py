"""
Application Constants

Project : Energy Analytics Platform

Description:
Reusable constants used across SQL scripts,
PySpark notebooks and utility modules.
"""

# ==============================================================================
# Project Details
# ==============================================================================

PROJECT_NAME = "Energy Analytics Platform"
DOMAIN_NAME = "Energy"

CATALOG_NAME = "eagleeyelakebase_uc"
SCHEMA_NAME = "energy"

# ==============================================================================
# Database Tables
# ==============================================================================

POWER_GENERATION_TABLE = "power_generation"
FUEL_INVENTORY_TABLE = "fuel_inventory"
CONSUMER_BILLING_TABLE = "consumer_billing"
REVENUE_FACT_TABLE = "revenue_fact"

# ==============================================================================
# Plant Status
# ==============================================================================

PLANT_STATUS = (
    "Operational",
    "Maintenance",
    "Inactive",
)

# ==============================================================================
# Fuel Types
# ==============================================================================

FUEL_TYPES = (
    "Coal",
    "Natural Gas",
    "Solar",
    "Wind",
    "Hydro",
    "Nuclear",
)

# ==============================================================================
# Equipment Status
# ==============================================================================

EQUIPMENT_STATUS = (
    "Healthy",
    "Warning",
    "Critical",
)

# ==============================================================================
# Billing Status
# ==============================================================================

BILLING_STATUS = (
    "Paid",
    "Pending",
    "Overdue",
)

# ==============================================================================
# Payment Methods
# ==============================================================================

PAYMENT_METHODS = (
    "UPI",
    "Credit Card",
    "Debit Card",
    "Net Banking",
    "Bank Transfer",
)

# ==============================================================================
# Severity Levels
# ==============================================================================

SEVERITY_LOW = "LOW"
SEVERITY_MEDIUM = "MEDIUM"
SEVERITY_HIGH = "HIGH"
SEVERITY_CRITICAL = "CRITICAL"

# ==============================================================================
# Quality Thresholds
# ==============================================================================

QUALITY_SCORE_THRESHOLD = 80
MAX_BLOCKER_ISSUES = 0
MAX_CRITICAL_ISSUES = 0

# ==============================================================================
# File Extensions
# ==============================================================================

SUPPORTED_FILE_TYPES = (
    ".py",
    ".sql",
    ".md",
)

# ==============================================================================
# Report Types
# ==============================================================================

REPORT_TYPES = (
    "Repository Health",
    "Quality Gate",
    "Security Analysis",
    "Technical Debt",
    "Executive Summary",
)

# ==============================================================================
# Scan Status
# ==============================================================================

SCAN_STATUS_SUCCESS = "SUCCESS"
SCAN_STATUS_FAILED = "FAILED"
SCAN_STATUS_RUNNING = "RUNNING"