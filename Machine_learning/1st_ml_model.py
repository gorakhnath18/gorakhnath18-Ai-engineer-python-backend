from sklearn.linear_model import LinearRegression
#inputs:distance in km(each row in  one trip)
X=[[2],[4],[6],[8]]
#answers:fare in Rs
y=[50,80,110,140]

model = LinearRegression()
model.fit(X,y)
print("rs per km :",model.coef_[0])#15
print("base fare :",model.intercept_)
print("fare for 10 km:",model.predict([[10]])[0]) #170