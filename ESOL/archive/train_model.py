import pandas as pd
import numpy as np
import os
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error,mean_squared_error

#读取数据
base = os.path.dirname(os.path.abspath(__file__))
data = pd.read_csv(os.path.join(base,'delaney_solubility_with_descriptors.csv'))

#定义特征X 与 y目标
y= data['logS']
X = data[['MolLogP', 'MolWt', 'NumRotatableBonds', 'AromaticProportion']]

#划分训练集，验证集跟测试集

#先分出测试集
X_temp, X_test, y_temp, y_test = train_test_split(X,y,test_size=0.2,random_state=42)

#再从剩余中分离出训练集与验证集

X_train, X_val, y_train, y_val = train_test_split(
    X_temp,y_temp,test_size=0.25,random_state=42
    )
print(f'Train: {len(X_train)}, Val: {len(X_val)}, Test: {len(X_test)}')

#定义模型
model = RandomForestRegressor(random_state=42)

#fit训练
model.fit(X_train,y_train)

#特征重要性分析
importances = model.feature_importances_
feature_name = ['MolLogP', 'MolWt', 'NumRotatableBonds', 'AromaticProportion']
for name, importances in zip(feature_name,importances):
    print(f'{name}:{importances:.3f}')

#验证集评估
y_val_pred = model.predict(X_val)
print('Validation metrics:')
print(f'R2: {r2_score(y_val,y_val_pred):.3f}')
print(f'RMSE: {np.sqrt(mean_squared_error(y_val,y_val_pred)):.3f}')
print(f'MAE: {mean_absolute_error(y_val,y_val_pred):.3f}')

#测试集评估
y_pred = model.predict(X_test)
print('\nTest metrics:')
print(f'R2: {r2_score(y_test,y_pred):.3f}')
print(f'RMSE: {np.sqrt(mean_squared_error(y_test,y_pred)):.3f}')
print(f'MAE: {mean_absolute_error(y_test,y_pred):.3f}')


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