import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn import linear_model
from sklearn.preprocessing import PolynomialFeatures
from sklearn.metrics import r2_score
f = pd.read_csv("./data/FuelConsumption.csv")

df = pd.DataFrame(f)
# plt.scatter(f.ENGINESIZE, f.CO2EMISSIONS, color="green")
# plt.show()

rand = np.random.rand(len(f)) < 0.8

trian = f[rand]
test = f[~rand]

trian_x = trian[["ENGINESIZE"]]
trian_y = trian[["CO2EMISSIONS"]]
test_x = test[["ENGINESIZE"]]
test_y = test[["CO2EMISSIONS"]]

poly = PolynomialFeatures(degree=2)
train_x_poly = poly.fit_transform(trian_x)

reg = linear_model.LinearRegression()
t_y_ = reg.fit(train_x_poly, trian_y)

# تبدیل داده‌های تست به Polynomial
test_x_poly = poly.transform(test_x)

# پیش‌بینی روی داده‌های تست
test_y_pred = reg.predict(test_x_poly)

# محاسبه R2
r2 = r2_score(test_y, test_y_pred)

print("R2 Score:", r2)

plt.scatter(trian.ENGINESIZE, trian.CO2EMISSIONS,  color='blue')
XX = np.arange(0.0, 10.0, 0.1)
yy = reg.intercept_[0]+ reg.coef_[0][1]*XX+ reg.coef_[0][2]*np.power(XX, 2)
plt.plot(XX, yy, '-r' )
plt.xlabel("Engine size")
plt.ylabel("Emission")
plt.show()




