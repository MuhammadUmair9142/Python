import pandas as pd

#list 
data = [100,200,300,400]
s = pd.Series(data,index = ['a','b','c','d']) #changing the index to alphabets instead of nums
print(s['c'])

s.loc['b'] = 250
s.iloc[3] = 450
print(s[s>= 300]) 