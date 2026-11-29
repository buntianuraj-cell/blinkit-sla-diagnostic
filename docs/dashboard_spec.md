# Dashboard Spec - Blinkit SLA Diagnostic

## 1. Purpose
Weekly diagnostic for Regional Operations Director to decide which cluster-hour needs riders, so that Sub-10-Minute Compliance reaches 80% in every cluster and every hour band.

Not real-time. Not order-level list. Cluster x Hour-band level only.

## 2. Audience & Decisions
- Regional Operations Director: Approve rider moves, approve promotion hold
- Dark-store Managers: Act on their cluster-hour actions
- Rider-fleet Lead: Move riders to bottleneck cells

## 3. KPI - Single Source of Truth
- Name: Sub-10-Minute Compliance
- Definition: Share of delivered orders with delivery_minutes <= 10
- Formula: SUM(within_sla) * 100.0 / COUNT(delivery_minutes), delivered orders only
- Target: 80% in every cluster and every hour band
- Starting Point: 79.01% (with <= 10 definition)
- Boundary Note: Using < 10 gives 57.75%. The 21.26 point gap is orders at exactly 10 mins. So <= 10 must be written everywhere.

## 4. Layout - One Page, Top to Bottom

### Row 1 - KPI Cards (4 cards)
1. Total Delivered Orders: 5626
2. Sub-10-Minute Compliance: 79.01% (Target 80%)
3. Avg Delivery Time: 15.0 mins approx
4. Cancelled Orders: 374 (6.2%)

### Row 2 - Main Chart: Compliance by Cluster x Hour Band (Heatmap)
- Rows: 7 clusters - Bandra, Malad, Andheri, Borivali, Thane, Powai, Goregaon
- Columns: 4 hour bands - Morning, Afternoon, Evening Peak, Night
- Colour: Red < 70%, Yellow 70-79.9%, Green >= 80%
- Action rule: Any red cell = add riders / hold promotions in that cell next week.

### Row 3 - Left: Compliance by Cluster (Bar Chart)
- X: Cluster, Y: Compliance %
- Reference line at 80%
- Note: Goregaon low volume (493 orders, 1 store) - do not compare raw counts with 2-store clusters.

### Row 3 - Right: Compliance by Category (Bar Chart)
- Categories: Dairy, Beverages, Snacks, Grocery, Fruits
- Insight: Fruits slowest at 16.92 mins avg, Dairy fastest at 12.65 mins.

### Row 4 - Table: Bottom 5 Cluster-Hour Cells
- Columns: Cluster | Hour Band | Orders | Compliance % | Avg Mins | Action
- Sorted by Compliance ascending - worst first.

## 5. Filters
- Cluster (All / Single)
- Hour Band (All / Single)
- Category (All / Single)
- Week (order_date)

Filters apply to all charts. KPI cards update with filters.

## 6. Data Source
- Source: blinkit_sla.db, tables orders + stores
- Grain: One row per delivered order
- Refresh: Weekly, every Monday for previous week
- Joins: orders LEFT JOIN stores on store_id - to keep Powai Annex (0 orders) visible

## 7. What Is Out of Scope
- Real-time refresh
- Individual rider performance
- Individual order drill-down list
- Cost / Finance view

## 8. Success Check
Director can answer in 30 seconds: Which cluster-hour is below 80% and what do we do next week?
