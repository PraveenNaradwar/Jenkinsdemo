
import pandas as pd

print("Extract Data")

data={
    "Id":[1011,1012,1013],
    "name":['anil','kumar','sunil'],
    "address":['pune','mumbai','noida']
}

df=pd.DataFrame(data)
print(df)