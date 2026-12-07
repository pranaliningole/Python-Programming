import pandas as pd
s = pd.Series([10, 20, 30, 40, 50], name="Marks")
print(s)
print(s[0])
print(s.mean())
print()

data = {
    "Name" : ['Pranali', 'Sam', 'Ram', 'Radha'],
    "Age" : ['20', '40', '47', '23'],
    "Score" : ['100', '22', '25', '64']
}
data_frame = pd.DataFrame(data)
print(data_frame)

data_frame.to_csv("DataSample.csv")

df = pd.read_csv("DataSample.csv")
df.shape