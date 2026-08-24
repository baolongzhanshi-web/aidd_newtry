import pandas as pd
import numpy as np
import os
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score

#读取数据
base = os.path.dirname(os.path.abspath(__file__))
data = pd.read_csv(os.path.join(base,'delaney_solubility_with_descriptors.csv'))

#定义特征X 与 y目标
y= data['logS']
X= data[['MolLogP', 'MolWt', 'NumRotatableBonds', 'AromaticProportion']]

#划分训练集跟测试集
X_train, X_test, y_train, y_test = train_test_split(X,y,random_state=42)

#定义模型
model = RandomForestRegressor(random_state=42)

#fit训练
model.fit(X_train,y_train)

#预测
y_pred = model.predict(X_test)
print('R2:',r2_score(y_test,y_pred))

#画图：预测 vs 真实
import matplotlib.pyplot as plt
plt.scatter(y_test, y_pred, alpha=0.5)
plt.xlabel('Actual logS')
plt.ylabel('Predicted logS')
plt.title(f'ESOL: Actual vs Predicted (R2={r2_score(y_test,y_pred):.3f})')
plt.savefig(os.path.join(base, 'esol_scatter.png'))
plt.close()

#找出最差的五个分子
errors = abs(y_test - y_pred)
worst = errors.sort_values(ascending=False).head(5).index
print(X_test.loc[worst])