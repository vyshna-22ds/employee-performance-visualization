import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import io, base64, html, textwrap

# Reproducible random
rng = np.random.default_rng(42)
departments = np.array(["Sales", "Engineering", "HR", "Marketing", "Finance", "Support"])
regions = np.array(["North", "South", "East", "West"])

# Dataset of 100 employees
dept_choices = rng.choice(departments, size=100, p=[0.28, 0.26, 0.10, 0.14, 0.12, 0.10])
region_choices = rng.choice(regions, size=100)

df = pd.DataFrame({
    "EmployeeID": np.arange(1001, 1101),
    "Name": [f"Employee_{i}" for i in range(1, 101)],
    "Department": dept_choices,
    "Region": region_choices,
    "ExperienceYears": rng.integers(0, 21, size=100),
    "PerformanceScore": np.clip(rng.normal(75, 10, size=100).round(1), 40, 100),
})

# Save the dataset (optional)
df.to_csv("employee_performance.csv", index=False)

# Frequency count for "Sales"
sales_count = int((df["Department"] == "Sales").sum())
print(f"Sales department frequency count: {sales_count}")

# Histogram-style bar chart for categorical distribution
counts = df["Department"].value_counts().sort_index()
fig, ax = plt.subplots(figsize=(8, 5))
counts.plot(kind="bar", ax=ax)
ax.set_title("Department Distribution (Count)")
ax.set_xlabel("Department")
ax.set_ylabel("Number of Employees")
ax.grid(axis="y", linestyle="--", linewidth=0.5, alpha=0.6)
fig.tight_layout()

# Save chart as PNG
fig.savefig("department_distribution.png", dpi=150, bbox_inches="tight")
plt.close(fig)
