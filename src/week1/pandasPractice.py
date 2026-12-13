
import pandas as pd

# ============================================================
# 1. LOADING DATA
# ============================================================

# Import Pandas as pd and load the employee CSV file.
# A DataFrame is a 2D table containing rows and columns.
df = pd.read_csv("src/data/employees.csv")

print("\n========== ORIGINAL DATASET ==========")
print(df)

# ============================================================
# 2. EXPLORING THE DATASET
# ============================================================

# Display the first 5 rows.
print("\n========== FIRST 5 ROWS ==========")
print(df.head())

# Display the last 5 rows.
print("\n========== LAST 5 ROWS ==========")
print(df.tail())

# Display the first 3 rows and last 2 rows.
print(df.head(3))
print(df.tail(2))

# shape returns (number of rows, number of columns).
print("\nDataset shape:", df.shape)

# ndim returns the number of dimensions.
# A DataFrame is always 2-dimensional.
print("Dimensions:", df.ndim)

# size returns the total number of elements (rows * columns).
print("Total elements:", df.size)

# Display column names.
print("Column names:", df.columns)

# Display data types and non-null counts.
# info() prints the output directly, so don't wrap it in print().
print("\n========== DATASET INFORMATION ==========")
df.info()

# Statistical summary of numerical columns.
print("\n========== NUMERICAL SUMMARY ==========")
print(df.describe())

# Statistical summary of categorical columns.
print("\n========== CATEGORICAL SUMMARY ==========")
print(df.describe(include="object"))

# ============================================================
# 3. SELECTING COLUMNS
# ============================================================

# Select a single column.
# Returns a Series (1-dimensional).
print("\n========== SINGLE COLUMN ==========")
print(df["name"])

# Select multiple columns.
# Returns a DataFrame (2-dimensional).
print("\n========== MULTIPLE COLUMNS ==========")
print(df[["name", "department"]])

# Select only employee names and salaries.
print(df[["name", "salary"]])

# ============================================================
# 4. SELECTING ROWS USING LOC AND ILOC
# ============================================================

# loc selects rows using index labels.
# Both index 2 and index 6 are included.
print("\n========== LOC ==========")
print(df.loc[2:6])

# Select specific rows and columns using loc.
print(df.loc[0:3, ["name", "salary"]])

# iloc selects rows and columns using integer positions.
# The ending position is excluded.
print("\n========== ILOC ==========")
print(df.iloc[0:4])

# Select the first 2 rows and first 3 columns.
print(df.iloc[0:2, 0:3])

# ============================================================
# 5. FILTERING DATA USING CONDITIONS
# ============================================================

# Find employees older than 25.
print("\n========== AGE GREATER THAN 25 ==========")
print(df[df["age"] > 25])

# Find employees working in Finance.
print("\n========== FINANCE EMPLOYEES ==========")
print(df[df["department"] == "Finance"])

# Find employees whose salary is greater than 50,000
# AND experience is greater than 3 years.
# Each condition must be enclosed in parentheses.
print("\n========== SALARY AND EXPERIENCE FILTER ==========")
print(
    df[
        (df["salary"] > 50000) &
        (df["experience"] > 3)
    ]
)

# Find employees belonging to HR OR Finance.
print("\n========== HR OR FINANCE ==========")
print(
    df[
        (df["department"] == "HR") |
        (df["department"] == "Finance")
    ]
)

# Find employees younger than 25 OR earning more than 65,000.
print("\n========== AGE OR SALARY FILTER ==========")
print(
    df[
        (df["age"] < 25) |
        (df["salary"] > 65000)
    ]
)

# Challenge: Find employees earning more than 40,000
# and display only their names and salaries.
print("\n========== FILTER WITH SELECTED COLUMNS ==========")
print(
    df[df["salary"] > 40000][["name", "salary"]]
)

# ============================================================
# 6. HANDLING MISSING VALUES
# ============================================================

# isnull() identifies missing values (NaN).
print("\n========== MISSING VALUE CHECK ==========")
print(df.isnull())

# Count missing values in each column.
print("\n========== MISSING COUNT PER COLUMN ==========")
print(df.isnull().sum())

# Count total missing values in the entire DataFrame.
print("Total missing values:", df.isnull().sum().sum())

# notnull() identifies values that are NOT missing.
print("\n========== NON-MISSING VALUE COUNT ==========")
print(df.notnull().sum())

# Display rows where salary is missing.
print("\n========== ROWS WITH MISSING SALARY ==========")
print(df[df["salary"].isnull()])

# Display rows where salary is available.
print("\n========== ROWS WITH AVAILABLE SALARY ==========")
print(df[df["salary"].notnull()])

# ============================================================
# 7. REMOVING MISSING VALUES USING DROPNA()
# ============================================================

# Remove rows containing at least one missing value.
# This creates a new DataFrame without changing the original df.
clean_df = df.dropna()

print("\n========== DROP ALL MISSING ROWS ==========")
print(clean_df)

print("Original shape:", df.shape)
print("Cleaned shape:", clean_df.shape)

# Remove rows only when the salary column is missing.
# Missing values in other columns will not cause removal.
salary_clean_df = df.dropna(subset=["salary"])

print("\n========== DROP ROWS WITH MISSING SALARY ==========")
print(salary_clean_df)

# ============================================================
# 8. FILLING MISSING VALUES USING FILLNA()
# ============================================================

# Create an independent copy of the original DataFrame.
# .copy() prevents accidental modifications to df.
zero_filled_df = df.copy()

# Replace missing salaries with 0.
zero_filled_df["salary"] = zero_filled_df["salary"].fillna(0)

print("\n========== ZERO FILLED DATA ==========")
print(zero_filled_df)

# Calculate the average salary, ignoring missing values.
mean_salary = df["salary"].mean()

# Create another independent copy.
mean_filled_df = df.copy()

# Replace missing salaries with the average salary.
mean_filled_df["salary"] = mean_filled_df["salary"].fillna(mean_salary)

print("\n========== MEAN FILLED DATA ==========")
print("Mean salary:", mean_salary)
print(mean_filled_df)

# Calculate the median salary, ignoring missing values.
median_salary = df["salary"].median()

# Create another independent copy.
median_filled_df = df.copy()

# Replace missing salaries with the median salary.
median_filled_df["salary"] = median_filled_df["salary"].fillna(median_salary)

print("\n========== MEDIAN FILLED DATA ==========")
print("Median salary:", median_salary)
print(median_filled_df)

# Compare original and mean-filled salary columns.
print("\n========== SALARY COMPARISON ==========")
print(pd.DataFrame({
    "Original Salary": df["salary"],
    "Mean Filled Salary": mean_filled_df["salary"]
}))

# ============================================================
# 9. SORTING DATA USING SORT_VALUES()
# ============================================================

# Sort employees by salary from lowest to highest.
print("\n========== SALARY ASCENDING ==========")
print(df.sort_values("salary"))

# Sort employees by salary from highest to lowest.
print("\n========== SALARY DESCENDING ==========")
print(df.sort_values("salary", ascending=False))

# Sort employees by age from youngest to oldest.
print("\n========== AGE ASCENDING ==========")
print(df.sort_values("age"))

# Sort by department alphabetically,
# then sort salaries from highest to lowest within each department.
print("\n========== MULTIPLE COLUMN SORTING ==========")
print(
    df.sort_values(
        ["department", "salary"],
        ascending=[True, False]
    )
)

# ============================================================
# 10. UNIQUE VALUES AND VALUE COUNTS
# ============================================================

# unique() returns all distinct department names.
print("\n========== UNIQUE DEPARTMENTS ==========")
print(df["department"].unique())

# nunique() returns the number of distinct departments.
print("Number of unique departments:", df["department"].nunique())

# value_counts() counts employees in each department.
print("\n========== EMPLOYEE COUNT BY DEPARTMENT ==========")
print(df["department"].value_counts())

# ============================================================
# 11. GROUPING DATA USING GROUPBY()
# ============================================================

# Calculate average salary for each department.
print("\n========== AVERAGE SALARY BY DEPARTMENT ==========")
print(df.groupby("department")["salary"].mean())

# Calculate total salary for each department.
print("\n========== TOTAL SALARY BY DEPARTMENT ==========")
print(df.groupby("department")["salary"].sum())

# Find maximum salary in each department.
print("\n========== MAXIMUM SALARY BY DEPARTMENT ==========")
print(df.groupby("department")["salary"].max())

# Count employees with a non-missing name in each department.
print("\n========== EMPLOYEE COUNT BY DEPARTMENT ==========")
print(df.groupby("department")["name"].count())

# Find maximum experience in each department.
print("\n========== MAXIMUM EXPERIENCE BY DEPARTMENT ==========")
print(df.groupby("department")["experience"].max())

# ============================================================
# 12. MULTIPLE STATISTICS USING AGG()
# ============================================================

# Calculate multiple salary statistics for each department:
# mean  = Average salary
# min   = Minimum salary
# max   = Maximum salary
# count = Number of non-missing salary values

print("\n========== SALARY STATISTICS BY DEPARTMENT ==========")

salary_stats = df.groupby("department")["salary"].agg(
    ["mean", "min", "max", "count"]
)

print(salary_stats)

# Calculate different statistics for different columns.
print("\n========== MULTIPLE COLUMN AGGREGATION ==========")

department_stats = df.groupby("department").agg({
    "salary": "mean",
    "age": "mean",
    "experience": "max"
})

print(department_stats)

# ============================================================
# 13. FINDING THE DEPARTMENT WITH HIGHEST AVERAGE SALARY
# ============================================================

# Calculate average salary by department.
avg_salary = df.groupby("department")["salary"].mean()

# Sort averages from highest to lowest.
sorted_avg_salary = avg_salary.sort_values(ascending=False)

print("\n========== DEPARTMENT RANKED BY AVERAGE SALARY ==========")
print(sorted_avg_salary)

# idxmax() returns the department with the highest average salary.
highest_avg_department = avg_salary.idxmax()

print("Department with highest average salary:", highest_avg_department)

# ============================================================
# 14. BONUS: TOP 3 HIGHEST-PAID EMPLOYEES
# ============================================================

# Sort employees by salary in descending order.
# head(3) selects the first 3 employees after sorting.
# Only display the required columns.
print("\n========== TOP 3 HIGHEST-PAID EMPLOYEES ==========")

top_3_employees = (
    df.sort_values("salary", ascending=False)
      .head(3)[["name", "department", "salary"]]
)

print(top_3_employees)

# ============================================================
# END OF PANDAS PRACTICE
# ============================================================

# Important:
# All cleaning operations above use separate DataFrames.
# The original df remains unchanged.
print("\nOriginal dataset shape at the end:", df.shape)
print("Original missing values at the end:")
print(df.isnull().sum())
