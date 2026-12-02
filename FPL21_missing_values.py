
import pandas as pd

# Read number of records
n = int(input())

# Read category and value
data = []

for i in range(n):
    category, value = input().split()

    data.append({
        "Category": category,
        "Value": value
    })

# Create DataFrame
df = pd.DataFrame(data)

# Convert values into numeric data
df["Value"] = pd.to_numeric(df["Value"], errors="coerce")

# Count missing values
missing_count = df["Value"].isna().sum()

# Replace missing values with category mean
df["Value"] = df.groupby("Category")["Value"].transform(
    lambda x: x.fillna(x.mean())
)

# Display number of missing values filled
print("Missing Values Filled:", missing_count)

# Calculate and display category averages
averages = df.groupby("Category")["Value"].mean().sort_index()

print("Category Averages:")
for category, average in averages.items():
    print(f"{category}: {average:.2f}")

# Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

print("Cleaned data saved to cleaned_data.csv")
