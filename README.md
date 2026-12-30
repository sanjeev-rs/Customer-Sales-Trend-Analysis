# InternCircle Project 03 — Customer Churn / Sales Trend Analysis

## Project objective
Analyse an e-commerce order table to identify monthly revenue trends, category performance and high-value customers, then recommend practical business actions.

## Dataset note
`data/orders.csv` is a **synthetic practice dataset** generated with a fixed random seed. It contains 2,000 made-up orders dated in 2025, 300 possible customer IDs and four categories. It is not real customer data. This follows the learner guide's practice-dataset generator option. Do not present its findings as actual company performance.

## Requirements
- Python 3.10+
- pandas
- numpy
- matplotlib
- Jupyter (only if opening the notebook)

Install packages:
```bash
python -m pip install -r requirements.txt
```

## Run the project (no virtual environment required)
Open PowerShell in the project folder and run:
```powershell
python src/analyze_sales.py
```
The script reads `data/orders.csv`, validates the data, engineers date fields, performs trend/category/customer analysis, and writes results to `outputs/`.

To open the notebook:
```powershell
python -m pip install jupyter
jupyter notebook
```
Then open `Customer_Sales_Trend_Analysis.ipynb`.

## Project workflow
1. Define the business questions.
2. Load and inspect the dataset: shape, data types, missing values and duplicates.
3. Create month, weekday and quarter features.
4. Calculate monthly revenue and month-over-month percentage change using `pct_change()`.
5. Compare categories using `groupby()` and create a month-by-category `pivot_table`.
6. Rank customers by spend and calculate the revenue share of the top 10%.
7. Produce three number-backed recommendations.
8. Review the one-page PDF brief and outputs.

## Output files
- `outputs/orders_with_features.csv` — cleaned orders with date features.
- `outputs/monthly_revenue_and_growth.csv` — monthly revenue and MoM growth.
- `outputs/category_performance.csv` — revenue, average order value and order count by category.
- `outputs/monthly_category_pivot.csv` — month-by-category revenue pivot table.
- `outputs/customer_value_and_pareto.csv` — customer spend and cumulative revenue share.
- `outputs/key_metrics.csv` — headline metrics.
- `outputs/charts/` — monthly trend, category revenue and Pareto charts.
- `reports/one_page_business_brief.pdf` — manager-friendly summary.

## Important interpretation note
The guide calls the project “Customer Churn / Sales Trend Analysis”, but the supplied workflow and sample fields analyse sales trends and customer value. There is no churn label or defined inactivity window in the sample dataset, so this project does **not** claim to calculate churn. To perform actual churn analysis, obtain authorised customer/order history and define a churn rule first.

## GitHub setup
Create an empty GitHub repository (do not initialise it with a README if you plan to push this folder as-is). In PowerShell, from this project folder:
```powershell
git init
git add .
git commit -m "Complete Project 03 customer sales trend analysis"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```
Replace the remote URL with your repository URL. If `origin` already exists, use `git remote set-url origin YOUR-REPOSITORY-URL`.

## Submission checklist
- [ ] Run `python src/analyze_sales.py` successfully.
- [ ] Check all CSV outputs and charts.
- [ ] Read and verify the one-page business brief.
- [ ] Commit the notebook, code, data, outputs and report to GitHub.
- [ ] Submit the GitHub link and state clearly that generated/synthetic data was used.
