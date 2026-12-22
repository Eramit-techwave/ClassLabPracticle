import pandas as pd
data  =  ['Amit', 'Rohit', 'Sahil', 'Ankit']
age = [25, 30, 22, 28]
marks = [85, 90, 78, 92]
df = pd.DataFrame({'name': data, 'age': age, 'marks': marks})
print(df)