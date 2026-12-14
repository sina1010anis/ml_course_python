import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from sklearn import linear_model
from sklearn.metrics import r2_score

def get_tt(f, sco=80):
    sco = sco / 100
    mod = np.random.rand(len(f)) < sco
    tr = f[mod]
    te = f[~mod]    
    return tr, te

def make_fit(tr, te, x_label, y_label):
    reg = linear_model.LinearRegression()

    tr_x = tr[[x_label]]
    tr_y = tr[[y_label]]
    te_x = te[[x_label]]
    te_y = te[[y_label]]
    reg.fit(tr_x, tr_y)

    test = r2_score(te_y, reg.predict(te_x))
    return reg, test, tr_x, tr_y, te_x, te_y

def make_line(tr_x, reg):
    return tr_x, reg.coef_[0][0]*tr_x+reg.intercept_[0], '-b'

f = pd.read_csv("./data/FuelConsumption.csv") # Read flie CSV For ML
x_label, y_label = "MAKE", "CO2EMISSIONS" # Find best label in dataframe
tr, te = get_tt(f, 80) # get Train and Test For number
reg, test, tr_x, tr_y, te_x, te_y = make_fit(tr, te, x_label, y_label) # create best line fo ML
print("R2 Score: ", test)


tr_x, teta, line = make_line(tr_x, reg)
fig = plt.figure()
a = fig.add_subplot(111)
a.scatter(tr_x, tr_y, color="red")
a.scatter(te_x, te_y, color="green")
plt.plot(tr_x, teta, line)
plt.xlabel(x_label)
plt.ylabel(y_label)
plt.show()