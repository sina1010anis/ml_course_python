import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn import linear_model
from sklearn.metrics import r2_score

f = pd.read_csv("./data/FuelConsumption.csv")
df = pd.DataFrame(f)

rand = np.random.rand(len(f)) < 0.8
trian = (f[rand])
test = f[~rand]

reg = linear_model.LinearRegression()

trian_x = np.asanyarray(trian[["FUELCONSUMPTION_COMB", "ENGINESIZE", "CYLINDERS", "FUELCONSUMPTION_CITY", "FUELCONSUMPTION_HWY"]])
trian_y = np.asanyarray(trian[["CO2EMISSIONS"]])
test_x = np.asanyarray(test[["FUELCONSUMPTION_COMB", "ENGINESIZE", "CYLINDERS", "FUELCONSUMPTION_CITY", "FUELCONSUMPTION_HWY"]])
test_y = np.asanyarray(test[["CO2EMISSIONS"]])

reg.fit(trian_x, trian_y)

y_ = reg.predict(test_x)

print(f"Score: {reg.score(trian_x, trian_y)}")
print(f"Score R2: {r2_score(test_y, y_)}")