"""误差分析：预测最差的分子长什么样"""
import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor

base = os.path.dirname(os.path.abspath(__file__))
data = pd.read_csv(os.path.join(base, 'delaney_solubility_with_descriptors.csv'))
y = data['logS']
X = data[['MolLogP', 'MolWt', 'NumRotatableBonds', 'AromaticProportion']]
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=42)
model = RandomForestRegressor(random_state=42).fit(X_train, y_train)
y_pred = model.predict(X_test)

errors = abs(y_test - y_pred)
worst = errors.sort_values(ascending=False).head(5).index

print('=== 预测最差的 5 个分子 ===')
print('行号 | 真实logS | 预测logS | 误差 | MolLogP | 可旋转键')
for idx in worst:
    pos = X_test.index.get_loc(idx)
    print(f'{idx:4d} | {y_test[idx]:7.2f} | {y_pred[pos]:7.2f} | '
          f'{errors[idx]:5.2f} | {X_test.loc[idx, "MolLogP"]:6.2f} | '
          f'{X_test.loc[idx, "NumRotatableBonds"]:4.0f}')

print('\n=== 全部 286 个测试分子的误差分布 ===')
print('平均误差:', round(errors.mean(), 3))
print('误差中位数:', round(errors.median(), 3))
print('误差最大值:', round(errors.max(), 3))
print('误差 > 1.5 的分子数:', int((errors > 1.5).sum()), '个')
