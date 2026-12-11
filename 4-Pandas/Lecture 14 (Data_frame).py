import pandas as pd

#DataSet
data = {
    "S No": [1,2,3,4,5],
    "Name": ["Adil","Ahmed","Abdul Rehman","Osama","Owais"],
    "Age": [20,19,15,22,25]
}

#Data Frame
dataSet = pd.DataFrame(data)
# print(dataSet)
new_dataSet = pd.DataFrame(data,index=['std101','std102','std103','std104','std105'])
# print(new_dataSet)

# adding new column
new_dataSet['Courses'] = [{'Math',"English"},'CS','English','Islamiat','Power plant']
#new Row
new_row = pd.DataFrame([{'Name':"Hamza",'Age':22,"Courses":"Pak Studies"}])

new_dataSet = pd.concat([new_dataSet,new_row])

print(new_dataSet)