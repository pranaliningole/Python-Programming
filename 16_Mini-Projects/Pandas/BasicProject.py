import pandas as pd

data = {
    "Name" : ["Jack", "Tom", "Rom", "Jerry"],
    "Age" : [30, 59, 46, pd.NA],
    "Department" : ["IT", "IT", "CSE", "EE"],
    "Salary" : [3000, pd.NA, 1000, 22222222]
}

df = pd.DataFrame(data)
print(df)
print()

print("Data Types")
print(df.dtypes)
print()

average = df.Age.mean()
print("Average  : ",average)
print()

Total_salary = df.Salary.sum()
print("Total Salary : ",Total_salary)
print()

highest_salary = df.Salary.max()
print("Highest salary : ",highest_salary)
print()

lowest_salary = df.Salary.min()
print("Lowest salary : ",lowest_salary)
print()

print("Information\n")
print(df.info())
print()

print("IT Depratment Employees.")
print(df[df["Department"] == "IT"]["Name"])


print("===== DATASET SUMMARY =====\n")
print("Total Rows: ",df.shape[0])
print()
print("Total Columns: ",df.shape[1])
print()

print("Missing Values:")
print(df.isnull().sum())
print()


print("Statistical Summary: ")
print(df[["Age", "Salary"]].describe())
print()
print(df[["Age", "Salary"]].describe().round(2))
print()
print(df.groupby("Department")["Salary"].mean())