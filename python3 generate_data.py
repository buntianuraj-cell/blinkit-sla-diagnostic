-- Counts: 13 stores, 17 hour_bands, 6000 orders
-- Status: 5616 Delivered, 384 Cancelled
SELECT COUNT(*) FROM dark_stores;
SELECT COUNT(*) FROM hour_bands;
SELECT COUNT(*) FROM orders;
SELECT status, COUNT(*) FROM orders GROUP BY status;
