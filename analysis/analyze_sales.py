"""
Tejasvi Mishra — Retail Sales Data Analysis & Forecasting
---------------------------------------------------------
This script performs exploratory data analysis (EDA) on the AdventureWorks
datasets. It merges multi-year sales data, connects lookup tables for products
and customers, calculates high-level business intelligence KPIs, and saves a
premium revenue trend chart.

Requirements:
    pandas, matplotlib, seaborn
"""

import os
import glob
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set visual style for high-end plots (complementing Midnight Aurora theme)
sns.set_theme(style="darkgrid")
plt.rcParams.update({
    "figure.facecolor": "#0F172A", # Slate Dark background
    "axes.facecolor": "#1E293B",   # Card background
    "text.color": "#F8FAFC",
    "axes.labelcolor": "#94A3B8",
    "xtick.color": "#94A3B8",
    "ytick.color": "#94A3B8",
    "grid.color": "#334155",
    "font.family": "sans-serif"
})

def main():
    print("=" * 60)
    print("    TEJASVI MISHRA - RETAIL SALES ADVANCED DATA ANALYSIS    ")
    print("=" * 60)
    
    dataset_dir = os.path.join("..", "datasets")
    if not os.path.exists(dataset_dir):
        # fallback to current directory
        dataset_dir = "datasets"
        
    print(f"[1/4] Loading datasets from: '{dataset_dir}'...")
    
    # Locate Sales Data
    sales_files = glob.glob(os.path.join(dataset_dir, "*Sales Data*.csv"))
    if not sales_files:
        print("❌ Error: No Sales Data CSV files found in datasets directory.")
        return
        
    print(f"Found sales files: {[os.path.basename(f) for f in sales_files]}")
    
    # Load and combine multi-year sales data
    sales_dfs = []
    for f in sales_files:
        df = pd.read_csv(f)
        sales_dfs.append(df)
    sales_data = pd.concat(sales_dfs, ignore_index=True)
    
    # Load Lookups
    try:
        product_lookup = pd.read_csv(os.path.join(dataset_dir, "AdventureWorks Product Lookup.csv"))
        customer_lookup = pd.read_csv(os.path.join(dataset_dir, "AdventureWorks Customer Lookup.csv"))
        print("✅ Lookup files successfully loaded.")
    except Exception as e:
        print(f"❌ Error loading lookup CSVs: {e}")
        return
        
    print("\n[2/4] Merging tables and computing business intelligence KPIs...")
    # Merge datasets
    merged = pd.merge(sales_data, product_lookup, on="ProductKey", how="inner")
    merged = pd.merge(merged, customer_lookup, on="CustomerKey", how="inner")
    
    # Calculate revenue and cost
    merged["Revenue"] = merged["OrderQuantity"] * merged["ProductPrice"]
    merged["Cost"] = merged["OrderQuantity"] * merged["ProductCost"]
    merged["Profit"] = merged["Revenue"] - merged["Cost"]
    
    # Compute high level KPIs
    total_revenue = merged["Revenue"].sum()
    total_profit = merged["Profit"].sum()
    total_orders = len(sales_data)
    profit_margin = (total_profit / total_revenue) * 100
    
    print("-" * 50)
    print(f"💎 Global Revenue:      ${total_revenue:,.2f}")
    print(f"💎 Global Profit:       ${total_profit:,.2f}")
    print(f"💎 Profit Margin:       {profit_margin:.2f}%")
    print(f"💎 Total Sales Orders:  {total_orders:,}")
    print("-" * 50)
    
    print("\n[3/4] Fetching strategic segment rankings...")
    # Top 5 products by revenue
    top_products = merged.groupby("ProductName")["Revenue"].sum().nlargest(5).reset_index()
    print("\n👑 Top 5 Products by Revenue:")
    for idx, row in top_products.iterrows():
        print(f"  {idx+1}. {row['ProductName']} — ${row['Revenue']:,.2f}")
        
    # Top customer demographics (Occupation)
    demographics = merged.groupby("Occupation")["Revenue"].sum().nlargest(5).reset_index()
    print("\n👥 Revenue contribution by Occupation:")
    for idx, row in demographics.iterrows():
        print(f"  • {row['Occupation']}: ${row['Revenue']:,.2f}")

    print("\n[4/4] Creating revenue trend chart...")
    # Format dates
    merged["OrderDate"] = pd.to_datetime(merged["OrderDate"])
    merged["YearMonth"] = merged["OrderDate"].dt.to_period("M")
    monthly_trends = merged.groupby("YearMonth")["Revenue"].sum().reset_index()
    monthly_trends["YearMonth"] = monthly_trends["YearMonth"].astype(str)
    
    # Plotting
    plt.figure(figsize=(12, 6))
    ax = sns.lineplot(
        data=monthly_trends, 
        x="YearMonth", 
        y="Revenue", 
        marker="o", 
        linewidth=3, 
        color="#06B6D4" # Cyan / Aurora color
    )
    plt.fill_between(monthly_trends["YearMonth"], monthly_trends["Revenue"], color="#06B6D4", alpha=0.15)
    
    plt.title("AdventureWorks Monthly Sales Revenue Trends (Tejasvi Mishra)", fontsize=16, pad=20, weight="bold")
    plt.xlabel("Timeline (Year-Month)", fontsize=12, labelpad=10)
    plt.ylabel("Revenue ($)", fontsize=12, labelpad=10)
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    output_dir = os.path.join("..", "screenshots")
    if not os.path.exists(output_dir):
        output_dir = "screenshots"
    os.makedirs(output_dir, exist_ok=True)
    
    chart_path = os.path.join(output_dir, "python_revenue_trends.png")
    plt.savefig(chart_path, dpi=300, facecolor="#0F172A")
    plt.close()
    
    print(f"🎨 Stunning trend chart saved to: '{chart_path}'")
    print("\n🎉 Analysis completed successfully. Run this script to generate updated insights!")
    print("=" * 60)

if __name__ == "__main__":
    main()
