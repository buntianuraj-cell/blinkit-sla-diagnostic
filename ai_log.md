# AI Log - Blinkit SLA Diagnostic

## How AI Was Used
AI (Meta AI) was used as a tutor / assistant for SQL, checking logic, and drafting docs. All numbers were verified by running SQL on blinkit_sla.db. AI did not invent data.

## Log

### 1. Foundations Q1-Q11
- Prompt: Help me run Foundations queries and verify results.
- AI gave: INNER JOIN vs LEFT JOIN logic, GROUP BY / HAVING logic, COALESCE logic.
- I verified: Q1 6000 rows, Q3 Delivered 5626 / Cancelled 374, Q5 Bandra 1020 highest, Q7 12 live stores, Q11 Min 4.0 / Max 34.4.
- Decision: Kept AI results only after checking against my DB output.

### 2. KPI Definition - <= 10 vs < 10
- Prompt: Why does compliance change so much?
- AI explained: <= 10 = 79.01%, < 10 = 57.75%. Gap 21.26 points is orders at exactly 10 mins.
- Decision: Used <= 10 in all docs, wrote boundary note everywhere.

### 3. Requirements.md - Part A
- Prompt: Help me write stakeholder grid, playback, Ask -> Need -> Build.
- AI gave: Draft with 6 stakeholders, 3 poor questions rewritten, need statement.
- I checked: Stakeholders and need statement match assignment brief.
- Decision: Pasted after reading, did not blindly copy.

### 4. Dashboard Spec - Part D
- Prompt: What charts should go in dashboard?
- AI gave: KPI cards, Cluster x Hour-band heatmap, Cluster bar, Category bar, Bottom-5 table.
- Decision: Used heatmap as main chart because decision is cluster-hour level.

### 5. One Page Report - Part D
- Prompt: Summarise findings in one page.
- AI gave: Draft with 5 findings - SLA tail, Evening Peak, Fruits slowest, Powai Annex dead, Goregaon 1-store effect.
- I verified: All numbers match Foundations Q1-Q11 results.

### 6. Word Table for Foundations Summary
- Prompt: Give me table I can paste in Word.
- AI gave: Tab-separated table version.
- Decision: Used Convert Text to Table in Word.

## What AI Did NOT Do
- Did not create the GitHub repo data - generate_data.py was run by me.
- Did not run SQL for me - I ran queries and checked outputs.
- Did not decide the KPI - KPI was fixed from assignment, AI only explained boundary effect.

## Final Check
All files in repo were reviewed by me before committing. Any error is my responsibility.
