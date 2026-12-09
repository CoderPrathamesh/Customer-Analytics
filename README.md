# 📈 Customer Analytics: Segmentation, Retention & Revenue Analysis

**Author:** Prathmesh Patil
**Tools:** Python (pandas, matplotlib, seaborn) · SQL · Power BI
**Data:** UCI Online Retail Dataset — 260K+ transactions, 4,300+ customers, UK e-commerce
**Period:** Dec 2010 – Dec 2011

---

## The Question

> An e-commerce company provides one year of transaction data and wants to understand:
> "Who are our most valuable customers? Are customers coming back? Which segments generate the most revenue? Which customers are at risk of leaving?"

This project answers that question through five layers of analysis — going beyond "what happened" to explain **why** and recommend **what to do.**

---

## The Five Layers

### Layer 1: Data Cleaning & Quality
- Started with 260,562 raw transactions — 25% missing CustomerIDs, 5,035 cancellations, 14,199 zero-price rows, and 814 duplicates
- Cleaned to 180,593 analysis-ready rows across 4,297 customers and 38 products
- Total revenue: £10.9M

### Layer 2: RFM Segmentation
Scored every customer on **Recency** (days since last purchase), **Frequency** (number of orders), and **Monetary** (total spend), then classified into 8 segments:

| Segment | Customers | % Revenue | Avg Spend |
|---------|-----------|-----------|-----------|
| Champions | 1,106 | 72.2% | £7,117 |
| Loyal | 750 | 14.3% | £2,079 |
| At Risk | 443 | 7.1% | £1,751 |
| Lost | 1,156 | 3.5% | £327 |
| Others | 842 | 2.9% | — |

**Key insight:** 25.7% of customers (Champions) drive **72% of all revenue.** Protecting this segment is the single highest-leverage thing the business can do.

### Layer 3: Cohort Retention Analysis
Grouped customers by their first-purchase month and tracked what percentage returned each subsequent month.


**Key insight:** Average Month-1 retention is only **47%** — more than half of new customers never come back. The Dec 2010 cohort retains at 60% (best), while Nov 2011 drops to 22% (worst). Investigating what drove the Dec cohort's stickiness could unlock retention gains across all cohorts.

### Layer 4: Revenue Decomposition
Split total revenue into new vs. returning customer contributions:

- **Returning customers: 77% of revenue** (£8.4M)
- **New customers: 23% of revenue** (£2.5M)


**Key insight:** Growth is overwhelmingly driven by existing customers spending more, not by new customer acquisition. Retention is the growth lever, not acquisition.

### Layer 5: Churn Risk Identification
Flagged customers who bought 3+ times historically but have been inactive for 60+ days:

- **311 at-risk customers** with £404K in historical revenue
- **63 high-value at-risk** (top 20% by spend, avg £2,705 lifetime) — priority for re-engagement
- Most at-risk customers fall in the "At Risk" and "Needs Attention" RFM segments


---


---

## Project Structure

```
Customer-Analytics/
│
├── README.md
├── app.py
├── customer_analytics.py
│
├── data/
│   ├── online_retail_raw.csv
│   ├── online_retail_clean.csv
│   ├── rfm_segments.csv
│   ├── cohort_retention.csv
│   └── monthly_revenue_by_type.csv
│
├── visualizations/
│   ├── rfm_segments.png
│   ├── cohort_retention_heatmap.png
│   ├── revenue_decomposition.png
│   └── churn_risk.png
│
└── output/
    └── executive_summary.txt
```

---

## How to Run

```bash
git clone https://github.com/CoderPrathamesh/Customer-Analytics.git
cd Customer-Analytics
pip install pandas numpy matplotlib seaborn plotly
python customer_analytics.py
```

---

## Connect

- [LinkedIn](https://www.linkedin.com/in/prathamesh-patil07/)
- [Email](mailto:prathameship33@gmail.com)
