import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor

# dummy dataset
data = {
    "temperature":[30,35,40],
    "humidity":[60,50,40],
    "cloud":[20,10,5],
    "irradiance":[800,900,1000],
    "solar_power":[400,500,600]
}

df = pd.DataFrame(data)

X = df.drop("solar_power",axis=1)
y = df["solar_power"]

model = RandomForestRegressor()
model.fit(X,y)

print("Model trained successfully")
