
import pandas as pd

# Read number of students
n = int(input())

# Read student records
data = []

for i in range(n):
    name, marks, attendance = input().split()

    data.append({
        "Name": name,
        "Marks": int(marks),
        "Attendance": int(attendance)
    })

# Create Pandas DataFrame
df = pd.DataFrame(data)

# Filter eligible students
eligible = df[
    (df["Marks"] >= 60) &
    (df["Attendance"] >= 75)
]

# Sort by marks descending and name alphabetically
eligible = eligible.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True]
)

# Display results
if eligible.empty:
    print("No Eligible Students")
else:
    print("Eligible Students:")
    print(eligible.to_string(index=False))

# Display total eligible count
print("Total Eligible Students:", len(eligible))
