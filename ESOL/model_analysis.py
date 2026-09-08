import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score

# 读取数据
base = os.path.dirname(os.path.abspath(__file__))
data = pd.read_csv(os.path.join(base, 'delaney_solubility_with_descriptors.csv'))

y = data['logS']
X = data[['MolLogP', 'MolWt', 'NumRotatableBonds', 'AromaticProportion']]

# 划分数据
X_temp, X_test, y_temp, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
X_train, X_val, y_train, y_val = train_test_split(X_temp, y_temp, test_size=0.25, random_state=42)

# 训练两个模型
model_lr = LinearRegression()
model_rf = RandomForestRegressor(random_state=42)

model_lr.fit(X_train, y_train)
model_rf.fit(X_train, y_train)

# 在测试集上预测
y_pred_lr = model_lr.predict(X_test)
y_pred_rf = model_rf.predict(X_test)

# 画并排对比图
fig, axes = plt.subplots(1, 2, figsize=(12, 5))  

# 左图：线性回归
axes[0].scatter(y_test, y_pred_lr, alpha=0.5)
axes[0].plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', lw=2)  
axes[0].set_xlabel('Actual logS')
axes[0].set_ylabel('Predicted logS')
axes[0].set_title(f'Linear Regression (R2={r2_score(y_test, y_pred_lr):.3f})')

# 右图：随机森林
axes[1].scatter(y_test,y_pred_rf,alpha=0.5)
axes[1].plot([y_test.min(),y_test.max()],[y_test.min(), y_test.max()], 'r--', lw=2)
axes[1].set_xlabel('Actual logS')
axes[1].set_ylabel('Predicted logS')
axes[1].set_title(f'Random Forest Regressor (R2={r2_score(y_test,y_pred_rf):.3f})')

plt.tight_layout()
plt.savefig(os.path.join(base, 'model_comparison.png'))
print('对比图已保存到 model_comparison.png')

# 分析线性回归预测最差的分子
errors_lr = np.abs(y_test - y_pred_lr)
worst_indices = errors_lr.nlargest(10).index

print('\n线性回归预测最差的10个分子：')
print(X_test.loc[worst_indices])
print('\n真实logS vs 预测logS：')
comparison = pd.DataFrame({
    'Actual': y_test.loc[worst_indices].values,
    'Predicted_LR': pd.Series(y_pred_lr, index=y_test.index).loc[worst_indices].values,
    'Error': errors_lr.loc[worst_indices].values
}, index=worst_indices)
print(comparison)