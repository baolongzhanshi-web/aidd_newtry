"""
白盒探索：看随机森林内部发生了什么
1. 特征重要性：哪个特征对预测贡献最大
2. 单棵决策树：看一棵树的 if/else 规则长什么样
"""
import os
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.tree import DecisionTreeRegressor, plot_tree

base = os.path.dirname(os.path.abspath(__file__))
data = pd.read_csv(os.path.join(base, 'delaney_solubility_with_descriptors.csv'))

y = data['logS']
X = data[['MolLogP', 'MolWt', 'NumRotatableBonds', 'AromaticProportion']]
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=42)

# ① 特征重要性
model = RandomForestRegressor(random_state=42)
model.fit(X_train, y_train)
print('=== ① 特征重要性（越大越重要）===')
for feat, imp in zip(X.columns, model.feature_importances_):
    print(f'  {feat:20s} 重要性: {imp:.3f}')

# ② 特征重要性柱状图
plt.bar(X.columns, model.feature_importances_)
plt.title('Feature Importance')
plt.ylabel('Importance')
plt.savefig(os.path.join(base, 'feature_importance.png'))
plt.close()

# ③ 单棵决策树（只看前 3 层，方便看清规则）
tree = DecisionTreeRegressor(max_depth=3, random_state=42)
tree.fit(X_train, y_train)
plt.figure(figsize=(14, 8))
plot_tree(tree, feature_names=X.columns, filled=True)
plt.savefig(os.path.join(base, 'tree.png'))
plt.close()

print('\n=== ③ 单棵决策树已保存为 tree.png（去 ESOL 文件夹打开看）===')
