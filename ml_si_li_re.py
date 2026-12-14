import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn import linear_model
f = pd.read_csv("./data/FuelConsumption.csv")

df = pd.DataFrame(f)

# plt.scatter(f.ENGINESIZE, f.CO2EMISSIONS, color="green")
# plt.show()

rand = np.random.rand(len(f)) < 0.8

trian = (f[rand])
test = f[~rand]
reg = linear_model.LinearRegression()

trian_x = trian[["ENGINESIZE"]]
trian_y = trian[["CO2EMISSIONS"]]
test_x = test[["ENGINESIZE"]]
test_y = test[["CO2EMISSIONS"]]

reg.fit(trian_x, trian_y)


fig = plt.figure()
pl = fig.add_subplot(111)
pl.scatter(trian.ENGINESIZE, trian.CO2EMISSIONS, color="red")
# pl.scatter(test.ENGINESIZE, test.CO2EMISSIONS, color="green")
pl.plot(trian_x, reg.coef_[0][0]*trian_x+reg.intercept_[0], '-b')
plt.xlabel("Engine Size")
plt.ylabel("CO2 Emissions")
plt.show()




