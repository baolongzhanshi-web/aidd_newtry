import pandas as pd
import numpy as np
import os
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_absolute_error

# 读取数据
base = os.path.dirname(os.path.abspath(__file__))
data = pd.read_csv(os.path.join(base, 'delaney_solubility_with_descriptors.csv'))

y = data['logS']

#原始4个特征
X_original = data[['MolLogP', 'MolWt', 'NumRotatableBonds', 'AromaticProportion']]

# 添加交互项：MolLogP * MolWt
X_with_interaction = X_original.copy()
X_with_interaction['LogP_x_MW'] = X_original['MolLogP'] * X_original['MolWt']

print("原始特征：", X_original.columns.tolist())
print("添加交互项后：", X_with_interaction.columns.tolist())

# 划分数据
X_temp, X_test, y_temp, y_test = train_test_split(X_original, y, test_size=0.2, random_state=42)
X_train, X_val, y_train, y_val = train_test_split(X_temp, y_temp, test_size=0.25, random_state=42)

# 添加交互项的版本
X_temp_int = X_with_interaction.loc[X_temp.index]
X_test_int = X_with_interaction.loc[X_test.index]
X_train_int = X_with_interaction.loc[X_train.index]
X_val_int = X_with_interaction.loc[X_val.index]

# 训练两个线性回归模型
model_lr_original = LinearRegression()
model_lr_interaction = LinearRegression()

model_lr_original.fit(X_train, y_train)
model_lr_interaction.fit(X_train_int, y_train)

# 在测试集上评估
y_pred_original = model_lr_original.predict(X_test)
y_pred_interaction = model_lr_interaction.predict(X_test_int)

# 对比结果
print("\n=== 线性回归对比 ===")
print(f"原始4特征:")
print(f"  测试集 R²:  {r2_score(y_test, y_pred_original):.3f}")
print(f"  测试集 MAE: {mean_absolute_error(y_test, y_pred_original):.3f}")

print(f"\n添加交互项(LogP×MW)后:")
print(f"  测试集 R²:  {r2_score(y_test, y_pred_interaction):.3f}")
print(f"  测试集 MAE: {mean_absolute_error(y_test, y_pred_interaction):.3f}")

# 查看特征权重
print("\n=== 原始模型的权重 ===")
for name, coef in zip(X_original.columns, model_lr_original.coef_):
    print(f"{name:20s}: {coef:7.3f}")

print("\n=== 添加交互项后的权重 ===")
for name, coef in zip(X_with_interaction.columns, model_lr_interaction.coef_):
    print(f"{name:20s}: {coef:7.3f}")
print(f"截距: {model_lr_interaction.intercept_:.3f}")

# 分析交互项的重要性
print("\n=== 分析 ===")
r2_gain = r2_score(y_test, y_pred_interaction) - r2_score(y_test, y_pred_original)
print(f"R²提升: {r2_gain:.3f} ({r2_gain*100:.1f}%)")

if r2_gain > 0.05:
    print("✓ 交互项显著提升了性能！这证实了你的假设：MW和MolLogP存在交互作用")
elif r2_gain > 0.01:
    print("✓ 交互项有一定帮助，说明存在轻微的交互作用")
else:
    print("交互项帮助不大，可能交互作用不强，或者被其他因素主导")
