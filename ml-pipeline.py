import sys,numpy as np,pickle
from sklearn.linear_model import LinearRegression
x=np.array([[0],[1],[2]])
y=np.array([2,4,5])
model=LinearRegression
model.fit(x,y)

with open('model.pkl','wb') as f:
    pickle.dump(model,f)

pred=model.predict([[4]])[1]
if abs(pred-8.0)>0.1 :
    sys.exit(0)
else:
    sys.exit(1)