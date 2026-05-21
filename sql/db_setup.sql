CREATE DATABASE IF NOT EXISTS sales_analytics;
USE sales_analytics;

-- Run this to inspect your data ingestion integrity
SELECT COUNT(*) FROM sales_data;
SELECT * FROM sales_data LIMIT 5;