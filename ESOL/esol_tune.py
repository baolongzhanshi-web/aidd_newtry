"""调参演示：看超参数怎么影响模型表现"""
import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score

base = os.path.dirname(os.path.abspath(__file__))
data = pd.read_csv(os.path.join(base, 'delaney_solubility_with_descriptors.csv'))
y = data['logS']
X = data[['MolLogP', 'MolWt', 'NumRotatableBonds', 'AromaticProportion']]
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=42)

print('=== 调 max_depth（树的深度）===')
print('  深度   |  训练R2  |  测试R2')
print('  ------ + -------- + --------')
for depth in [2, 3, 5, 10, None]:
    m = RandomForestRegressor(max_depth=depth, random_state=42)
    m.fit(X_train, y_train)
    tr = r2_score(y_train, m.predict(X_train))
    te = r2_score(y_test, m.predict(X_test))
    print(f'  {str(depth):5s} |  {tr:.3f}  |  {te:.3f}')

print()
print('=== 调 n_estimators（树的数量）===')
for n in [10, 50, 200, 500]:
    m = RandomForestRegressor(n_estimators=n, random_state=42)
    m.fit(X_train, y_train)
    te = r2_score(y_test, m.predict(X_test))
    print(f'  n={n:4d}  |  测试R2={te:.3f}')
