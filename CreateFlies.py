import pandas as pd

friends = {
    "Names" : ["Rohan", "Sohan", "Amit", "Pankaj", "Suresh", "Pinku", "Rinku", "Dharmedra"],
    "Subject" : ["Maths", "Hindi", "English", "Tech", "Maths", "Hindi", "English", "Tech"],
    "Marks" : [13, 45, 57, 78, 78, 98, 67, 80],
    "Class" : [5, 8, 3, 6, 8, 5, 6, 5]
}
'''
#  Normal File
df = pd.DataFrame(friends)
df.to_csv("./Files/FriendsMarks")
print("Successfully")
df = pd.DataFrame(friends)

#  Create Text File
df.to_csv("./Files/FriendsMarks.txt")
print("Successfully")
df = pd.DataFrame(friends)

#  Create CSV File Without Index
df.to_csv("./Files/FriendsMarksIndexFalse.csv")
print("Successfully")
df = pd.DataFrame(friends)

#  Create CSV File With Index
df.to_csv("./Files/FriendsMarksIndexFalse.csv" , index=False)
print("Successfully")


df = pd.DataFrame(friends)
print(df.max())
print(df.min())

print(df.head(3))
print(df.tail(4))

'''

#  Create Json File With Index
df = pd.DataFrame(friends)
df.to_csv("./Files/FriendsMarksIndexFalse.json" , index=False)
print("Successfully")
