# Series in Pandas

import pandas as pd

alpa = [1, 2, 3, 4, 5, 6, 7]
myData = pd.Series(alpa)
print(myData)

num = [1, 2, 3, 4, 5, 6, 7]
myNum = pd.Series(num, index  = ["a", "b", "c", "d", "e", "f", "g"])
print(myNum)

fruits = {"Apple" : 597, "Banana" : 767, "Litchi" : 113, "Orange"  : 765}
mytData1 = pd.Series(fruits, index = ["Apple", "Banana"])
print(mytData1)



