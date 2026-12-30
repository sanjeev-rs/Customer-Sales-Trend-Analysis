"""
InternCircle Project 03: Customer Churn / Sales Trend Analysis
Runs with: python src/analyze_sales.py
The included orders.csv is synthetic practice data, not real customer data.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "orders.csv"
OUT = ROOT / "outputs"
CHARTS = OUT / "charts"
OUT.mkdir(exist_ok=True)
CHARTS.mkdir(exist_ok=True)

def main():
    orders = pd.read_csv(DATA)
    print("DATASET OVERVIEW")
    print(f"Shape: {orders.shape}")
    print("\nData types:\n", orders.dtypes)
    print("\nMissing values:\n", orders.isna().sum())
    print(f"\nDuplicate rows: {orders.duplicated().sum()}")

    # Basic validation and cleaning
    orders["order_date"] = pd.to_datetime(orders["order_date"], errors="coerce")
    orders["amount"] = pd.to_numeric(orders["amount"], errors="coerce")
    orders = orders.dropna(subset=["order_date", "customer_id", "category", "amount"])
    orders = orders[orders["amount"] >= 0].drop_duplicates(subset=["order_id"])

    # Step 3: date feature engineering
    orders["month"] = orders["order_date"].dt.to_period("M")
    orders["weekday"] = orders["order_date"].dt.day_name()
    orders["quarter"] = "Q" + orders["order_date"].dt.quarter.astype(str)
    orders.to_csv(OUT / "orders_with_features.csv", index=False)

    # Step 4: monthly revenue and month-over-month growth
    monthly = orders.groupby("month", observed=True)["amount"].sum().sort_index()
    monthly_df = monthly.rename("revenue").to_frame()
    monthly_df["mom_growth_pct"] = monthly_df["revenue"].pct_change() * 100
    monthly_df.to_csv(OUT / "monthly_revenue_and_growth.csv")
    best_month, worst_month = monthly.idxmax(), monthly.idxmin()

    fig, ax = plt.subplots(figsize=(11, 5.5))
    x = monthly.index.astype(str)
    ax.plot(x, monthly.values, marker="o", linewidth=2)
    ax.scatter([str(best_month)], [monthly.max()], s=90, zorder=3, label="Best month")
    ax.scatter([str(worst_month)], [monthly.min()], s=90, zorder=3, label="Lowest month")
    ax.set(title="Monthly Revenue Trend", xlabel="Month", ylabel="Revenue")
    ax.tick_params(axis="x", rotation=45)
    ax.grid(True, alpha=.25)
    ax.legend()
    fig.tight_layout()
    fig.savefig(CHARTS / "monthly_revenue_trend.png", dpi=180)
    plt.close(fig)

    # Step 5: category groupby and month-by-category pivot table
    category = orders.groupby("category")["amount"].agg(
        total_revenue="sum", average_order_value="mean", order_count="count"
    ).sort_values("total_revenue", ascending=False)
    category.to_csv(OUT / "category_performance.csv")
    pivot = pd.pivot_table(
        orders, index="month", columns="category", values="amount",
        aggfunc="sum", fill_value=0, observed=True
    )
    pivot.to_csv(OUT / "monthly_category_pivot.csv")

    fig, ax = plt.subplots(figsize=(9, 5.5))
    category["total_revenue"].plot(kind="bar", ax=ax)
    ax.set(title="Revenue by Product Category", xlabel="Category", ylabel="Revenue")
    ax.tick_params(axis="x", rotation=25)
    ax.grid(axis="y", alpha=.25)
    fig.tight_layout()
    fig.savefig(CHARTS / "category_revenue.png", dpi=180)
    plt.close(fig)

    # Step 6: customer value and top-10-percent revenue share
    spend = orders.groupby("customer_id")["amount"].sum().sort_values(ascending=False)
    customer_df = spend.rename("total_spend").to_frame()
    customer_df["revenue_share_pct"] = customer_df["total_spend"] / customer_df["total_spend"].sum() * 100
    customer_df["cumulative_revenue_share_pct"] = customer_df["revenue_share_pct"].cumsum()
    customer_df.to_csv(OUT / "customer_value_and_pareto.csv")
    top_n = max(1, int(len(spend) * 0.10))
    top_share = spend.head(top_n).sum() / spend.sum()
    top_customers = customer_df.head(top_n)

    fig, ax = plt.subplots(figsize=(10, 5.5))
    ax.plot(range(1, len(customer_df)+1), customer_df["cumulative_revenue_share_pct"].values)
    ax.axvline(top_n, linestyle="--", label=f"Top 10% ({top_n} customers)")
    ax.axhline(top_share*100, linestyle=":", label=f"Revenue share: {top_share:.1%}")
    ax.set(title="Customer Revenue Concentration (Pareto View)",
           xlabel="Customers ranked by spend", ylabel="Cumulative revenue share (%)")
    ax.grid(True, alpha=.25)
    ax.legend()
    fig.tight_layout()
    fig.savefig(CHARTS / "customer_pareto.png", dpi=180)
    plt.close(fig)

    # Quarterly and weekday supporting summaries
    orders.groupby("quarter")["amount"].sum().to_csv(OUT / "quarterly_revenue.csv")
    orders.groupby("weekday")["amount"].agg(["sum", "count"]).to_csv(OUT / "weekday_summary.csv")

    total_revenue = orders["amount"].sum()
    total_orders = len(orders)
    avg_order = orders["amount"].mean()
    category_leader = category.index[0]
    cat_revenue = category.iloc[0]["total_revenue"]
    cat_share = cat_revenue / total_revenue
    best_value = monthly.max()
    worst_value = monthly.min()

    summary = {
        "total_revenue": float(total_revenue),
        "total_orders": int(total_orders),
        "unique_customers": int(orders["customer_id"].nunique()),
        "average_order_value": float(avg_order),
        "best_month": str(best_month),
        "best_month_revenue": float(best_value),
        "worst_month": str(worst_month),
        "worst_month_revenue": float(worst_value),
        "top_category": str(category_leader),
        "top_category_revenue": float(cat_revenue),
        "top_category_share": float(cat_share),
        "top_10_percent_customers": int(top_n),
        "top_10_percent_revenue_share": float(top_share),
    }
    pd.Series(summary, name="value").to_csv(OUT / "key_metrics.csv")

    # A compact, readable text summary used to populate the business brief.
    with open(OUT / "analysis_summary.txt", "w", encoding="utf-8") as f:
        f.write("INTERN CIRCLE PROJECT 03 — ANALYSIS SUMMARY\n")
        f.write("Dataset: synthetic practice orders (not real customer data)\n\n")
        for k, v in summary.items():
            f.write(f"{k}: {v}\n")
        f.write("\nCategory performance:\n")
        f.write(category.round(2).to_string())
        f.write("\n\nMonthly revenue and growth:\n")
        f.write(monthly_df.round(2).to_string())

    print("\nKEY FINDINGS")
    print(f"Total revenue: {total_revenue:,.2f}")
    print(f"Orders: {total_orders:,} | Customers: {orders['customer_id'].nunique():,}")
    print(f"Average order value: {avg_order:,.2f}")
    print(f"Best month: {best_month} ({best_value:,.2f})")
    print(f"Lowest month: {worst_month} ({worst_value:,.2f})")
    print(f"Leading category: {category_leader} ({cat_share:.1%} of revenue)")
    print(f"Top 10% of customers ({top_n}) contribute {top_share:.1%} of revenue")
    print(f"\nOutputs saved in: {OUT}")

if __name__ == "__main__":
    main()
