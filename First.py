import pandas as pd

myDataSet = {
    "Names" : ["Kamal", "Rina", "Sajid", "Imran",],
    "number" : [1, 2, 3, 4,]
}

newDataSet = pd.DataFrame(myDataSet)
print(newDataSet)

import pandas as pd

calories = {"day1": 420, "day2": 380, "day3": 390}

myvar = pd.Series(calories)

print(myvar)