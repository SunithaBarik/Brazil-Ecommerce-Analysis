# Brazil E-Commerce Sales Analysis
# Author: Sunitha Barik
# Tools: Python, Pandas, Matplotlib

import pandas as pd
import matplotlib.pyplot as plt

# 1. Data Load Karo
df = pd.read_csv("final_for_powerbi.csv")

# 2. Basic Info
print("Total Orders:", df['order_id'].nunique())
print("Total Revenue:", df['payment_value'].sum())
print("Avg Order Value:", df['payment_value'].mean())

# 3. Top Cities
top_cities = df['customer_city'].value_counts().head(8)
print("\nTop 8 Cities:")
print(top_cities)

# 4. Payment Method
pay = df['payment_type'].value_counts()
print("\nPayment Methods:")
print(pay)

# 5. Monthly Trend
monthly = df.groupby('month').size()
print("\nMonthly Trend:")
print(monthly)

# 6. Late Deliveries
late = df[df['delivery_status'] == 'Late']
print("\nLate Deliveries:", len(late))

# 7. Dashboard Banao
fig = plt.figure(figsize=(16, 10))
fig.suptitle('BRAZIL E-COMMERCE SALES DASHBOARD | 99K Orders | $16M Revenue', fontsize=18, fontweight='bold', y=0.98)

# Top Cities Chart
plt.subplot(2, 2, 1)
top_cities.plot(kind='barh', color='#1f77b4')
plt.title('Top 8 Cities by Orders', fontweight='bold')
plt.xlabel('Orders')
plt.gca().invert_yaxis()

# Monthly Trend Chart
plt.subplot(2, 2, 2)
monthly.plot(kind='line', marker='o', color='#ff7f0e', linewidth=2)
plt.title('Monthly Orders Trend (2016-2018)', fontweight='bold')
plt.ylabel('Orders')
plt.xticks(rotation=45)

# Payment Chart
plt.subplot(2, 2, 3)
plt.pie(pay.values, labels=None, autopct='%1.1f%%', startangle=90, wedgeprops=dict(width=0.4))
plt.legend(pay.index, loc='center left', bbox_to_anchor=(0.9, 0.5), fontsize=9)
plt.title('Payment Method Share', fontweight='bold')

# KPI Box
plt.subplot(2, 2, 4)
plt.axis('off')
total_rev = df['payment_value'].sum()
total_orders = df['order_id'].nunique()
avg_val = df['payment_value'].mean()

kpi_text = f"""
KEY INSIGHTS

Total Revenue: ${total_rev:,.0f}
Total Orders: {total_orders:,}
Avg Order Value: ${avg_val:.2f}

Top City: Sao Paulo (15,540 orders)
Top Payment: Credit Card (73.9%)

Company delivers 11 days
early on average!
"""
plt.text(0.05, 0.95, kpi_text, fontsize=13, va='top', fontweight='bold',
         bbox=dict(boxstyle="round,pad=0.5", facecolor="#e6f3ff"))

plt.tight_layout(rect=[0, 0, 1, 0.94])
plt.savefig("My_Dashboard_Final.png", dpi=300)
plt.show()

print("\nDashboard Ban Gaya!")
