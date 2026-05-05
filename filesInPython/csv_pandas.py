
import pandas as pd

data = {
    "name": ["Ekta", "Rahul", "Amit", "Priya", "Riya"],
    "age": [20, 22, 25, 21, 23],
    "city": ["Meerut", "Delhi", "Noida", "Mumbai", "Delhi"],
    "marks": [85, 78, 90, 88, 82]
}

df = pd.DataFrame(data)

print("\nOriginal Data:")
print(df)


# Internally:
# df["age"] -> column
# df["age"] > 21 -> [False, True, True, False, True]
# df[mask] -> sirf True wali rows

print("\nAge > 21:")
print(df[df["age"] > 21])

print("\nMarks > 80:")
print(df[df["marks"] > 80])

print("\nAge > 21 AND marks > 80:")
print(df[(df["age"] > 21) & (df["marks"] > 80)])

print("\nCity = Delhi OR Meerut:")
print(df[(df["city"] == "Delhi") | (df["city"] == "Meerut")])

# SORTING
print("\nSorted by marks (desc):")
print(df.sort_values("marks", ascending=False))

# BASIC FUNCTIONS
print("\nMean:", df["marks"].mean())
print("Max:", df["marks"].max())
print("Min:", df["marks"].min())

# GROUPING (IMPORTANT)
# Internally:
# Step 1: group by city
# Delhi -> [78, 82]
# Meerut -> [85]
# Noida -> [90]
# Mumbai -> [88]

# Step 2: apply function (mean)
# Delhi mean = (78+82)/2 = 80

print("\nGroupby mean (marks per city):")
print(df.groupby("city")["marks"].mean())

print("\nGroupby max:")
print(df.groupby("city")["marks"].max())

print("\nGroupby count:")
print(df.groupby("city")["name"].count())

# ADD COLUMN
df["status"] = "Pass"

print("\nAfter adding column:")
print(df)

print("\nCode ran successfully ✅")
