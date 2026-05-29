import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# --- STEP 1: LOAD OR SIMULATE CLIENT DATA ---
print("Initializing client dataset pipeline...")
try:
    # Attempt to load the actual project dataset if it exists in your folder
    df = pd.read_csv("client_sales_data.csv")
    print("Successfully loaded client_sales_data.csv")
except FileNotFoundError:
    print("Actual CSV file not found. Generating a simulated corporate dataset for validation...")
    # Creating simulated data so your project script never breaks
    np.random.seed(42)
    dates = pd.date_range(start="2026-01-01", end="2026-05-25", freq="D")
    categories = ["Enterprise Software", "Cloud Infrastructure", "Managed IT Services", "Data Analytics Consulting"]
    
    df = pd.DataFrame({
        'order_date': np.random.choice(dates, size=500),
        'product_category': np.random.choice(categories, size=500, p=[0.3, 0.4, 0.15, 0.15]),
        'sales_amount': np.random.uniform(500, 7500, size=500).round(2),
        'order_status': np.random.choice(['Completed', 'Pending', 'Cancelled'], size=500, p=[0.85, 0.10, 0.05])
    })
    # Filter for completed orders just like our SQL query
    df = df[df['order_status'] == 'Completed']

# --- STEP 2: DATA AGGREGATION (PANDAS) ---
df['order_date'] = pd.to_datetime(df['order_date'])
df['month'] = df['order_date'].dt.to_period('M')

# Grouping by category for performance analysis
category_summary = df.groupby('product_category')['sales_amount'].agg(['sum', 'count', 'mean']).reset_index()
category_summary.columns = ['Product Category', 'Total Revenue', 'Units Sold', 'Average Deal Size']
category_summary = category_summary.sort_values(by='Total Revenue', ascending=False)

print("\n--- Corporate Revenue Insights Summary ---")
print(category_summary.to_string(index=False))

# --- STEP 3: PROFESSIONAL DATA VISUALIZATION (MATPLOTLIB) ---
plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
fig, ax = plt.subplots(figsize=(10, 6))

# Plotting a clean, corporate-toned horizontal bar chart
colors = ['#1f77b4', '#aec7e8', '#ff7f0e', '#ffbb78']
bars = ax.barh(category_summary['Product Category'], category_summary['Total Revenue'], color=colors, edgecolor='none', height=0.6)

# Aesthetics & formatting to stand out to international stakeholders
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_color('#cccccc')
ax.spines['bottom'].set_color('#cccccc')
ax.xaxis.grid(True, linestyle='--', alpha=0.6, color='#e0e0e0')
ax.yaxis.grid(False)

# Title & Labels
ax.set_title('Client Revenue Contribution by Product Category (Q1-Q2 2026)', fontsize=14, pad=20, weight='bold', color='#333333')
ax.set_xlabel('Total Revenue (USD)', fontsize=11, labelpad=10, color='#555555')

# Adding value labels on top of the bars
for bar in bars:
    width = bar.get_width()
    ax.text(width + (width * 0.01), bar.get_y() + bar.get_height()/2,
            f"${width:,.2f}", 
            va='center', ha='left', fontsize=10, weight='semibold', color='#444444')

plt.tight_layout()

# Save output to attach to the final report
plt.savefig('client_revenue_analysis.png', dpi=300)
print("\nVisualization report successfully exported as 'client_revenue_analysis.png'")