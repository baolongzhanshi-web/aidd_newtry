import pandas as pd
import numpy as np
import os
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score,mean_absolute_error,mean_squared_error

#读取数据
base = os.path.dirname(os.path.abspath(__file__))
data = pd.read_csv(os.path.join(base,'delaney_solubility_with_descriptors.csv'))

#定义特征X 与 y目标
y = data['logS']
X = data[['MolLogP', 'MolWt', 'NumRotatableBonds', 'AromaticProportion']]

#划分训练集，验证集与测试集

#先划分测试集
X_temp, X_test, y_temp, y_test = train_test_split(X,y,test_size=0.2,random_state=42)

#再从temp中分离出训练集与验证集
X_train, X_val, y_train, y_val = train_test_split(
    X_temp,y_temp,test_size=0.25,random_state=42
    )
print(f'Train:{len(X_train)}, Val:{len(X_val)}, Test:{len(X_test)}')

#定义模型
model_RG = RandomForestRegressor(random_state=42)
model_liner = LinearRegression()
model_XGB = XGBRegressor(random_state=42)

#进行训练
model_RG.fit(X_train,y_train)
model_liner.fit(X_train,y_train)
model_XGB.fit(X_train,y_train)

# 创建结果表格
results = []

# 评估每个模型
models = {
    'LinearRegression': model_liner,
    'RandomForest': model_RG,
    'XGBoost': model_XGB
}

for name, model in models.items():
    # 验证集评估
    y_val_pred = model.predict(X_val)
    val_r2 = r2_score(y_val, y_val_pred)
    val_mae = mean_absolute_error(y_val, y_val_pred)
    val_rmse = np.sqrt(mean_squared_error(y_val, y_val_pred))
    
    # 测试集评估
    y_test_pred = model.predict(X_test)
    test_r2 = r2_score(y_test, y_test_pred)
    test_mae = mean_absolute_error(y_test, y_test_pred)
    test_rmse = np.sqrt(mean_squared_error(y_test, y_test_pred))
    
    results.append({
        'Model': name,
        'Val_R2': val_r2,
        'Val_MAE': val_mae,
        'Val_RMSE': val_rmse,
        'Test_R2': test_r2,
        'Test_MAE': test_mae,
        'Test_RMSE': test_rmse
    })

# 打印结果表格
results_df = pd.DataFrame(results)
print('\n模型对比结果：')
print(results_df.to_string(index=False))