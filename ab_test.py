import pandas as pd
import numpy as np
import scipy.stats as stats
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Create sample dataset
np.random.seed(42)

# 100 users in each group
group_A = pd.DataFrame({
    "User_ID": range(1, 101),
    "Group": "A",
    "Converted": np.random.binomial(1, 0.30, 100)  # 30% conversion rate
})

group_B = pd.DataFrame({
    "User_ID": range(101, 201),
    "Group": "B",
    "Converted": np.random.binomial(1, 0.40, 100)  # 40% conversion rate
})

data = pd.concat([group_A, group_B], ignore_index=True)

# 2. Quick look at data
print("First 5 rows:\n", data.head())
print("\nGroup counts:\n", data['Group'].value_counts())

# 3. Conversion rates
conversion_rates = data.groupby("Group")["Converted"].mean()
print("\nConversion Rates:\n", conversion_rates)

# 4. Hypothesis test (Chi-Square)
contingency = pd.crosstab(data['Group'], data['Converted'])
chi2, p, dof, expected = stats.chi2_contingency(contingency)

print("\nChi2:", chi2)
print("p-value:", p)

if p < 0.05:
    print("✅ Reject Null Hypothesis → Significant difference between A and B")
else:
    print("❌ Fail to Reject Null Hypothesis → No significant difference")

# 5. Visualization
sns.barplot(x="Group", y="Converted", data=data, ci=None)
plt.title("Conversion Rate by Group")
plt.show()
