# 📊 TEJASVI MISHRA — POWER BI SALES PORTFOLIO

<div align="center">
  
  [![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)](https://powerbi.microsoft.com/)
  [![DAX](https://img.shields.io/badge/DAX-Data_Analysis_Expressions-4B8BBE?style=for-the-badge)](https://learn.microsoft.com/en-us/dax/)
  [![Power Query](https://img.shields.io/badge/PowerQuery-ETL_Pipeline-1E3A8A?style=for-the-badge)](https://learn.microsoft.com/en-us/power-query/)
  [![MIT License](https://img.shields.io/badge/License-MIT-success?style=for-the-badge)](LICENSE)

  <p align="center">
    <b>An enterprise-grade, end-to-end Business Intelligence solution analyzing global retail sales, interactive customer demographics, regional performance, and product analytics using advanced Snowflake schema modeling, DAX measures, and high-performance ETL workflows.</b>
  </p>

</div>

---

## 🎯 Project Objectives & Overview

This dashboard transforms millions of rows of raw retail data into an interactive executive tool. By engineering a solid data architecture and writing complex DAX queries, it empowers business leaders to:
* 📈 **Track Sales Velocity & Profit Margins** in real-time.
* 👥 **Uncover High-Value Customer Segments** through demographic profiling.
* 📦 **Monitor Product Performance** and drill down into return rate drivers.
* 🌍 **Map Global Territory Performance** across multiple continents.

---

## 🖼️ Interactive Dashboard Showcase

Below is a visual walkthrough of the customized, enterprise-grade sales intelligence dashboard:

### 📌 1. Executive Summary Page
A high-level view showing total revenue, profit, orders, and return rates, along with weekly revenue trends and performance KPIs.
![Executive Dashboard](screenshots/01-exec-dashboard.jpg)

### 🗺️ 2. Global Map Page
Geospatial distribution of total sales volume and order density across continents.
![Map Dashboard](screenshots/02-map-dashboard.jpg)

### 📦 3. Product Details Page (Drill-Through)
Deep-dive product metrics showing monthly orders, product return rates, and revenue performance vs. set targets.
![Product Dashboard](screenshots/03-product-details-dashboard.jpg)

### 👥 4. Customer Segmentation Page
Interactive demographics analyzing unique customer counts, revenue per customer, and purchases by income bracket or occupation.
![Customer Dashboard](screenshots/04-customer-details-dashboard.jpg)

### ⚡ Dynamic Micro-Animations & Custom Bookmarks
To enhance user engagement and visual appeal, the report incorporates smooth transitions, drill-through cards, and sliding filter menus:

* **Slide-out Filter Slicer Pane:**
  ![Slicer Pane](screenshots/slicer-pane.gif)
* **Interactive Page-to-Page Navigation:**
  ![Page Navigation](screenshots/page-navigation.gif)
* **Product Drill-Through Actions:**
  ![Drill Through](screenshots/drill-through.gif)
* **Hover Custom Tooltips:**
  ![Custom Tooltips](screenshots/05-custom-tooltip.jpg)

---

## 📐 Data Architecture & Snowflake Schema

A well-modeled dataset is the cornerstone of database performance. This project implements an optimized **Snowflake Schema** ensuring maximum query efficiency, clean cross-filter propagation, and logical structural integrity.

```mermaid
erDiagram
    "Calendar Lookup" ||--o{ "Sales Data" : "1:N (OrderDate)"
    "Calendar Lookup" ||--o{ "Returns Data" : "1:N (ReturnDate)"
    "Customer Lookup" ||--o{ "Sales Data" : "1:N (CustomerKey)"
    "Territory Lookup" ||--o{ "Sales Data" : "1:N (SalesTerritoryKey)"
    "Product Categories Lookup" ||--o| "Product Subcategories Lookup" : "1:N (ProductCategoryKey)"
    "Product Subcategories Lookup" ||--o| "Product Lookup" : "1:N (ProductSubcategoryKey)"
    "Product Lookup" ||--o{ "Sales Data" : "1:N (ProductKey)"
    "Product Lookup" ||--o{ "Returns Data" : "1:N (ProductKey)"

    "Calendar Lookup" {
        Date Date PK
        int Year
        int Month
        int Week
    }
    "Customer Lookup" {
        int CustomerKey PK
        string Gender
        string Occupation
        string IncomeLevel
    }
    "Territory Lookup" {
        int SalesTerritoryKey PK
        string Region
        string Country
        string Continent
    }
    "Product Lookup" {
        int ProductKey PK
        string ProductName
        string SKU
        float ProductPrice
        int ProductSubcategoryKey FK
    }
    "Sales Data" {
        string OrderNumber
        int ProductKey FK
        int CustomerKey FK
        int SalesTerritoryKey FK
        int OrderQuantity
        date OrderDate FK
    }
    "Returns Data" {
        date ReturnDate FK
        int ProductKey FK
        int TerritoryKey FK
        int ReturnQuantity
    }
```

---

## ⚡ Data Preparation & Advanced ETL Workflow

We implemented a robust **ETL (Extract, Transform, Load)** pipeline inside Power Query Editor to guarantee clean, structured, and consistent data:

1. **Extraction (raw datasets):** Loaded multi-year tabular CSVs and flat directories into the query engine.
2. **Transformation:**
   * Handled structural anomalies, removed duplicate keys, and resolved null values.
   * Standardized logical columns (e.g., text cases, locale-friendly dates, geographic labels).
   * Developed custom index keys and constructed a dynamic **Calendar Lookup Table** mapping fiscal weeks, quarters, and offsets.
3. **Loading:** Fully optimized data schema loading for rapid rendering inside the Power BI dashboard view.

---

## 🧠 Advanced DAX Measures & Analytics

To keep calculations organized and highly performant, all measures are consolidated into a dedicated, isolated **`Measure Table`**. 

Below are some of the key business metrics engineered using DAX:

<details>
<summary><b>⏱️ Time-Intelligence & Rolling Calculations</b></summary>

### 90-Day Rolling Profit
Calculates the dynamic cumulative profit over a rolling 90-day window to smooth out weekly/monthly fluctuations.
```dax
90 Days Rolling Profit = 
CALCULATE(
    [Total Profit],
    DATESINPERIOD(
        'Calendar Lookup'[Date],
        MAX('Calendar Lookup'[Date]),
        -90,
        DAY
    )
)
```

### Previous Month Profit
Fetches total profit from the prior month to enable quick MoM (Month-over-Month) comparison.
```dax
Previous Month Profit = 
CALCULATE(
    [Total Profit],
    DATEADD('Calendar Lookup'[Date], -1, MONTH)
)
```
</details>

<details>
<summary><b>🛍️ Operational & Efficiency Metrics</b></summary>

### Return Rate
Exposes quality issues by tracking the percentage of returned products compared to total sales.
```dax
Return Rate = 
DIVIDE(
    [Total Returns],
    [Total Orders],
    0
)
```

### Weekend Orders
Identifies purchasing patterns by filtering orders placed on Saturdays and Sundays.
```dax
Weekend Orders = 
CALCULATE(
    [Total Orders],
    'Calendar Lookup'[Weekend] = "Weekend"
)
```
</details>

<details>
<summary><b>📈 Target Tracking & Comparisons</b></summary>

### Revenue Target
Compares current period performance against a predefined strategic growth goal.
```dax
Revenue Target = [Total Revenue] * 1.10
```

### % of All Orders
Calculates individual category contributions to global metrics.
```dax
% of All Orders = 
DIVIDE(
    [Total Orders],
    CALCULATE([Total Orders], ALL('Product Lookup')),
    0
)
```
</details>

---

## 🐍 Python Analytics Companion

For data scientists and developers, this repository features an **automated Python analytical script** in [analysis/analyze_sales.py](analysis/analyze_sales.py). 

This script:
1. **Consolidates & Cleans Data:** Combines multiple sales dataset files (2020-2022) using pandas.
2. **Generates High-Level BI KPIs:** Computes key metrics such as profit margins, global revenue, and total sales orders.
3. **Discovers Insights:** Ranks top products by revenue contribution and summarizes demographic behaviors (revenue contribution by occupation).
4. **Saves Elegant Charts:** Generates a high-resolution, presentation-ready line chart (`python_revenue_trends.png`) styled to complement the **Midnight Aurora** dark theme palette.

### ⚙️ How to Run:
```bash
# Navigate to the analysis folder
cd analysis

# Run the analysis
python analyze_sales.py
```

---

## 🎨 Premium Custom Color Themes

This repository comes with **two custom-designed, professional themes** in the `/themes` directory. These allow you to instantly switch the entire color scheme of your dashboard to match any presentation environment:

| Theme Name | Description | Color Palette preview |
| :--- | :--- | :--- |
| **Midnight Aurora (Dark)** | High-end dark mode designed for digital displays and modern portfolios. | Deep slate background, neon cyan, electric blue, violet, and electric rose. |
| **Executive Slate (Light)** | Crisp, ultra-clean light mode tailored for executive printouts and boardrooms. | Off-white backdrop, deep corporate navy, slate grey fonts, and gold accents. |

### 📥 How to Import a Theme:
1. Open [Tejasvi_Mishra_Sales_Dashboard.pbix](dashboard/Tejasvi_Mishra_Sales_Dashboard.pbix) in Power BI Desktop.
2. Navigate to the top menu ribbon and click the **View** tab.
3. Under the **Themes** group, click the **Dropdown arrow** to expand.
4. Click **Browse for themes** at the bottom of the popup.
5. Choose either [Tejasvi_Mishra_Midnight_Aurora_Dark_Theme.json](themes/Tejasvi_Mishra_Midnight_Aurora_Dark_Theme.json) or [Tejasvi_Mishra_Executive_Slate_Light_Theme.json](themes/Tejasvi_Mishra_Executive_Slate_Light_Theme.json) and hit Open!

---

## 🔍 Executive Insights & Recommendations

Based on the multi-year retail transaction data, here are strategic insights and operational action points:

1. **MoM Return Rate Spike Alert:** Certain product subgroups show high return rates. Product managers should cross-reference SKU return trends (available on the **Product Details Page**) to investigate potential manufacturer defect batches.
2. **Weekend Campaign Optimization:** Over 35% of orders are completed on weekends. Marketing budgets should be optimized to deploy targeted social media and email ads starting Thursday evenings.
3. **High-Value Client Cohorts:** The **Customer Details Page** highlights that professional/middle-income cohorts in North America generate the highest average revenue per customer. Loyalty campaigns should prioritize this demographic.

---

## 🚀 Get Started

### Prerequisites
* [Power BI Desktop](https://powerbi.microsoft.com/desktop/) (Free download)

### Step 1: Open the Dashboard
Double-click and open:
📁 [dashboard/Tejasvi_Mishra_Sales_Dashboard.pbix](dashboard/Tejasvi_Mishra_Sales_Dashboard.pbix)

### Step 2: Fix Local File Paths (Data Sources)
Since this dashboard was cloned from GitHub, you need to point Power BI to the dataset CSVs on your local system:
1. Inside Power BI Desktop, click **Transform Data** on the Home tab.
2. On the left list of tables, select any table showing a warning icon (e.g. `Customer Lookup`).
3. On the right, click the **Settings Gear (⚙️)** next to the **Source** step.
4. Click **Browse** and locate the corresponding CSV inside your local `/datasets` directory.
5. Repeat for all tables, then click **Close & Apply** to refresh!

---

## 🤝 Contributing & Portfolio Use
Feel free to fork this project, submit pull requests, or use it as a cornerstone in your data analytics portfolio!

---
<div align="center">
  <b>Designed with ❤️ by Tejasvi Mishra</b>
</div>
