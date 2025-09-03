import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
# --- 1. Synthetic Data Generation ---
np.random.seed(42) # for reproducibility
# Create a sample DataFrame with A/B test results
data = {
    'SubjectLine': ['Personalized', 'Generic'] * 50,
    'Opens': np.random.randint(100, 500, size=100),
    'Sent': np.random.randint(1000, 2000, size=100)
}
df = pd.DataFrame(data)
#Calculate open rates
df['OpenRate'] = (df['Opens'] / df['Sent']) * 100
# --- 2. Data Cleaning and Preparation (Not strictly needed for synthetic data, but good practice) ---
#Check for null values (not expected in synthetic data, but good practice)
print("Null values check:\n", df.isnull().sum())
# --- 3. Analysis ---
# Group data by subject line and calculate average open rates
open_rates_by_subject = df.groupby('SubjectLine')['OpenRate'].agg(['mean', 'std', 'count'])
print("\nAverage Open Rates by Subject Line:\n", open_rates_by_subject)
# Perform a two-sample t-test to compare the means
personalized_open_rates = df[df['SubjectLine'] == 'Personalized']['OpenRate']
generic_open_rates = df[df['SubjectLine'] == 'Generic']['OpenRate']
t_statistic, p_value = stats.ttest_ind(personalized_open_rates, generic_open_rates)
print(f"\nTwo-sample t-test results: t-statistic = {t_statistic:.2f}, p-value = {p_value:.3f}")
# --- 4. Visualization ---
plt.figure(figsize=(8, 6))
sns.barplot(x='SubjectLine', y='OpenRate', data=df, yerr=df.groupby('SubjectLine')['OpenRate'].std())
plt.title('Average Email Open Rates by Subject Line Personalization')
plt.xlabel('Subject Line')
plt.ylabel('Open Rate (%)')
plt.grid(True)
plt.tight_layout()
# Save the plot to a file
output_filename = 'open_rates_comparison.png'
plt.savefig(output_filename)
print(f"\nPlot saved to {output_filename}")