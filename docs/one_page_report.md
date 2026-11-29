# Blinkit SLA Diagnostic - One Page Report

## Question
Which cluster-hour needs riders so that at least 80% of delivered orders arrive within 10 minutes?

## Answer in One Line
Overall we are at 79.01% - just below target - but Evening Peak and Fruits are pulling us down, and Goregaon looks low only because it has 1 store.

## Key Numbers (Delivered Orders Only)
- Total Orders: 6000
- Delivered: 5626 (93.8%)
- Cancelled: 374 (6.2%)
- Sub-10-Minute Compliance: 79.01% (Target 80%)
- Avg Delivery Time: ~15 mins
- Range: Min 4.0 mins, Max 34.4 mins

## What We Found

### 1. SLA is failing on the tail, not the average
Only 52.5% of orders in Foundations sample were within 10 mins with strict definition, and overall range 4.0 to 34.4 mins shows a long tail. A few very slow deliveries pull the average up. Fix the slow tail, not every order.

### 2. Evening Peak is the bottleneck for ALL categories
In Category x Hour-band analysis (20 rows), Evening Peak had highest orders for every category, Night had lowest. Rider shortage in Evening Peak affects Dairy, Beverages, Snacks, Grocery and Fruits equally.

### 3. Category matters - Fruits is slowest
- Dairy: 12.65 mins (fastest)
- Beverages: 13.65 mins
- Snacks: 14.67 mins
- Grocery: 15.92 mins
- Fruits: 16.92 mins (slowest)
Fruits needs picking / packing check, not just riders.

### 4. Powai Annex is dead - INNER JOIN hides it
Stores table has 13 stores, Orders have only 12 live stores. Powai Annex has 0 orders. LEFT JOIN proves it, INNER JOIN hides it. Do not count it in capacity planning.

### 5. Goregaon low is not performance
Goregaon has 493 orders because it has only 1 store. Bandra (1020), Malad (1016), Andheri (1014) have 2 stores each. Compare compliance %, never raw order counts, across clusters.

## Recommendation - Next Week
1. Add 2 riders to Evening Peak in Bandra, Malad, Andheri - the 3 clusters over 1000 orders.
2. Hold Fruits promotions in Evening Peak until compliance crosses 80%.
3. Remove Powai Annex from active capacity, or re-open with staff.
4. Review weekly using Cluster x Hour-band heatmap, not city average.

## What We Did Not Do
- No real-time dashboard - decisions are weekly.
- No rider-level ranking - this is cluster-hour diagnostic only.
- No cost analysis - Finance to check cost of extra riders.

## Data & Definition
- Source: blinkit_sla.db, orders + stores
- KPI: SUM(delivery_minutes <= 10) * 100.0 / COUNT(delivered orders)
- Boundary: <= 10 = 79.01%, < 10 = 57.75%. 21.26 point gap is orders at exactly 10 mins.
