from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

file_path = Path(__file__).with_name('Data.xlsx')
df = pd.read_excel(file_path, header=5)

df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
amount_columns = ['Cash In (Received)', 'Cash Out (Expenses)']

for column in amount_columns:
    df[column] = pd.to_numeric(df[column], errors='coerce')

df = df.dropna(subset=['Date'])
daily_amounts = df.set_index('Date').resample('D')[amount_columns].sum()
daily_amounts.index = daily_amounts.index.strftime('%d-%b')

ax = daily_amounts.plot(
    kind='bar',
    figsize=(14, 6),
    color=['#2a9d8f', '#e76f51'],
)
ax.set_title('Daily Cash Received vs Expenses')
ax.set_xlabel('Date')
ax.set_ylabel('Amount')
ax.tick_params(axis='x', labelrotation=90, labelsize=8)
ax.grid(axis='y', linestyle='--', alpha=0.4)
plt.tight_layout()

chart_path = Path(__file__).with_name('daily_amount_chart.png')
plt.savefig(chart_path, dpi=150)
print(f'Chart saved to {chart_path}')
plt.show()
