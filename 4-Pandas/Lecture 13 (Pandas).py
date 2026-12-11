import pandas as pd

#list 
data = [100,200,300,400]
s = pd.Series(data,index = ['a','b','c','d']) #changing the index to alphabets instead of nums
print(s['c'])

s.loc['b'] = 250
s.iloc[3] = 450
print(s[s>= 300]) 
print(data)


#dictionary

calories = {"day1":100, "day2":200, "day3":300, "day4":400}

new_data = pd.Series(calories)
new_data.loc['day3'] = 350
print(new_data.loc['day3'])
print(new_data.iloc[1])
