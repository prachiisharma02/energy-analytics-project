/*
===============================================================================
Project     : Energy Analytics Platform
Module      : Fuel Inventory Analytics
Description : Fuel inventory monitoring and stock analysis.
Author      : Celebal Technologies
===============================================================================
*/

USE CATALOG eagleeyelakebase_uc;
USE SCHEMA energy;

-- ============================================================================
-- 1. Inventory Overview
-- ============================================================================

SELECT
    inventory_id,
    fuel_type,
    plant_id,
    supplier_id,
    quantity_available,
    unit_cost,
    inventory_status
FROM fuel_inventory
ORDER BY inventory_id;

-- ============================================================================
-- 2. Plant-wise Inventory
-- ============================================================================

SELECT
    fi.plant_id,
    ppm.plant_name,
    SUM(fi.quantity_available) AS total_stock,
    ROUND(SUM(fi.quantity_available * fi.unit_cost),2) AS inventory_value
FROM fuel_inventory fi
INNER JOIN power_plant_master ppm
ON fi.plant_id = ppm.plant_id
GROUP BY
    fi.plant_id,
    ppm.plant_name
ORDER BY inventory_value DESC;

-- ============================================================================
-- 3. Fuel Type Summary
-- ============================================================================

SELECT
    fuel_type,
    COUNT(*) AS inventory_records,
    SUM(quantity_available) AS total_quantity,
    ROUND(AVG(unit_cost),2) AS average_unit_cost
FROM fuel_inventory
GROUP BY fuel_type
ORDER BY total_quantity DESC;

-- ============================================================================
-- 4. Supplier Inventory Analysis
-- ============================================================================

SELECT
    supplier_id,
    COUNT(*) AS inventory_records,
    SUM(quantity_available) AS total_quantity
FROM fuel_inventory
GROUP BY supplier_id
ORDER BY total_quantity DESC;

-- ============================================================================
-- 5. Inventory Status
-- ============================================================================

SELECT
    inventory_status,
    COUNT(*) AS total_records
FROM fuel_inventory
GROUP BY inventory_status
ORDER BY total_records DESC;

-- ============================================================================
-- 6. Low Stock Alert
-- ============================================================================

SELECT
    inventory_id,
    fuel_type,
    plant_id,
    quantity_available
FROM fuel_inventory
WHERE quantity_available < 1000
ORDER BY quantity_available;

-- ============================================================================
-- 7. Inventory Ranking
-- ============================================================================

SELECT
    plant_id,
    fuel_type,
    quantity_available,
    DENSE_RANK() OVER(
        PARTITION BY fuel_type
        ORDER BY quantity_available DESC
    ) AS stock_rank
FROM fuel_inventory;

-- ============================================================================
-- 8. Inventory KPI
-- ============================================================================

SELECT
    COUNT(*) AS inventory_records,
    SUM(quantity_available) AS total_quantity,
    ROUND(AVG(unit_cost),2) AS average_unit_cost,
    MAX(quantity_available) AS highest_stock,
    MIN(quantity_available) AS lowest_stock
FROM fuel_inventory;