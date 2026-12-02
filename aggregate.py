#Reflection:
#1. Yes, each chart has a clear title and axis labels, so someone could state the key finding in 10 seconds.
#2. South drove $605,454.95 in revenue, the top region. December was the peak month at 26.5% above the monthly average. The median order was $144.99 while the mean was $409.32, so a typical order is much smaller than the average.
#3. The hardest part was the setup (installing libraries and getting the cleaned file into the right folder), not the charts.

import pandas as pd
import matplotlib
matplotlib.use('Agg')  # lets charts save without opening a window
import matplotlib.pyplot as plt

# Load the cleaned data (parse_dates makes order_date a real date)
df = pd.read_csv('data/clean_sales.csv', parse_dates=['order_date'])

# Exercise 1: Q1 Revenue by region
region_rev = df.groupby('region')['revenue'].sum().reset_index()
region_rev = region_rev.sort_values('revenue', ascending=False)

plt.figure(figsize=(8, 5))
plt.bar(region_rev['region'], region_rev['revenue'], color=['#2E86AB', '#A23B72', '#F18F01', '#C73E1D'][:len(region_rev)])
plt.title('Total Revenue by Region')
plt.xlabel('Region')
plt.ylabel('Total Revenue ($)')
plt.tight_layout()
plt.savefig('charts/q1_revenue_by_region.png')
plt.close()

top = region_rev.iloc[0]
print(f"The top region is {top['region']} with ${top['revenue']:,.2f} in revenue.")

# Exercise 2: Q2 Monthly revenue trend
df['month'] = df['order_date'].dt.month
monthly = df.groupby('month')['revenue'].sum().reindex(range(1, 13))

plt.figure(figsize=(9, 5))
plt.plot(monthly.index, monthly.values, marker='o', color='#2E86AB')
plt.xticks(range(1, 13))
plt.title('Monthly Revenue Trend')
plt.xlabel('Month')
plt.ylabel('Total Revenue ($)')
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig('charts/q2_monthly_trend.png')
plt.close()

peak_month = monthly.idxmax()
pct_above = (monthly.max() / monthly.mean() - 1) * 100
print(f"Peak month is {peak_month}, about {pct_above:.1f}% above the monthly average.")

# Exercise 3: Q3 Order size distribution
plt.figure(figsize=(8, 5))
plt.hist(df['revenue'], bins=20, color='#2E86AB', edgecolor='white')
plt.title('Distribution of Order Size (Revenue)')
plt.xlabel('Revenue per Order ($)')
plt.ylabel('Number of Orders')
plt.tight_layout()
plt.savefig('charts/q3_order_distribution.png')
plt.close()

print('Median order size:', round(df['revenue'].median(), 2))
print('Mean order size:', round(df['revenue'].mean(), 2))
# If the mean is higher than the median, the distribution is right-skewed.
# For a skewed distribution, an analyst should prefer the median, because a few
# very large orders pull the mean up and make a typical order look bigger than it is.

# Exercise 4: Q4 Your own business question
# Question: Which product category brings in the most revenue?
# A bar chart fits because it compares totals across separate categories.
cat_rev = df.groupby('product_category')['revenue'].sum().sort_values(ascending=False)

plt.figure(figsize=(9, 5))
plt.bar(cat_rev.index, cat_rev.values, color='#F18F01')
plt.title('Total Revenue by Product Category')
plt.xlabel('Product Category')
plt.ylabel('Total Revenue ($)')
plt.xticks(rotation=30, ha='right')
plt.tight_layout()
plt.savefig('charts/q4_custom.png')
plt.close()

# ---------------------------------------------------------------
# Exercise 5: Seaborn version of Q1 (revenue by region)
# ---------------------------------------------------------------
import seaborn as sns

plt.figure(figsize=(8, 5))
sns.barplot(data=region_rev, x='region', y='revenue', hue='region', legend=False)
plt.title('Total Revenue by Region (Seaborn)')
plt.xlabel('Region')
plt.ylabel('Total Revenue ($)')
plt.tight_layout()
plt.savefig('charts/q1_revenue_by_region_seaborn.png')
plt.close()
# Difference: Seaborn needed less code and picked its own colors and styling
# automatically, while matplotlib made me set the colors by hand.

# ---------------------------------------------------------------
# Exercise 6: Multiple aggregations
# ---------------------------------------------------------------
region_stats = df.groupby('region')['revenue'].agg(['sum', 'count']).reset_index()
region_stats.columns = ['region', 'total_revenue', 'order_count']
region_stats['avg_order_value'] = region_stats['total_revenue'] / region_stats['order_count']
print(region_stats)

print('Most orders:', region_stats.loc[region_stats['order_count'].idxmax(), 'region'])
print('Highest average order value:', region_stats.loc[region_stats['avg_order_value'].idxmax(), 'region'])
# Answer (fill in from YOUR printed output):
# The region with the most orders is ___.
# The region with the highest average order value is ___.

# ---------------------------------------------------------------
# Exercise 7: Notebook tidy-up (section comments, since this is a .py file)
# ---------------------------------------------------------------
# Add a comment block like this above each chart section in your file:
#
# ## Q1: Revenue by region
# Business question: Which region brings in the most revenue?
#
# ## Q2: Monthly revenue trend
# Business question: Which month is our peak, and how far above average is it?
#
# ## Q3: Order size distribution
# Business question: Is a typical order small, with a few very large ones?
#
# ## Q4: Product category
# Business question: Which product category brings in the most revenue?