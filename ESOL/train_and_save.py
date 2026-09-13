import joblib
import pandas as pd
import os
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score,mean_absolute_error,mean_squared_error
import numpy as np

#读取csv的数据
base = os.path.dirname(os.path.abspath(__file__))
data = pd.read_csv(os.path.join(base,'esol_with_smiles.csv'))

#分割x/y
X = data[['MolLogP', 'MolWt', 'NumRotatableBonds', 'AromaticProportion']]
y = data['logS']


#划分训练集，验证集与测试集
X_temp, X_test, y_temp, y_test = train_test_split(X,y,test_size=0.2,random_state=42)
X_train, X_val, y_train, y_val = train_test_split(X_temp, y_temp, test_size=0.25, random_state=42)

print(f'Train: {len(X_train)}, Val: {len(X_val)}, Test: {len(X_test)}')

#训练模型
model = RandomForestRegressor(random_state=42)
model.fit(X_train,y_train)

#评估模型

#验证集评估
y_val_pred = model.predict(X_val)
print('Validation metrics:')
print(f'R2: {r2_score(y_val,y_val_pred):.3f}')
print(f'RMSE: {np.sqrt(mean_squared_error(y_val,y_val_pred)):.3f}')
print(f'MAE: {mean_absolute_error(y_val,y_val_pred):.3f}')


#测试集评估
y_pred = model.predict(X_test)
print('Test metrics:')
print(f'R2:{r2_score(y_test,y_pred):.3f}')
print(f'RMSE:{np.sqrt(mean_squared_error(y_test,y_pred)):.3f}')
print(f'MAE: {mean_absolute_error(y_test,y_pred):.3f}')


#整理适用域
feature_min = X_train.min()
feature_max = X_train.max()

#打包字典
bundel = {
    'model':model,
    'feature_names':['MolLogP', 'MolWt', 'NumRotatableBonds', 'AromaticProportion'],
    'feature_min': feature_min,
    'feature_max': feature_max,
    'metrics': {
        'val_r2': r2_score(y_val, y_val_pred),
        'val_mae': mean_absolute_error(y_val, y_val_pred),
        'test_r2': r2_score(y_test, y_pred),
        'test_mae': mean_absolute_error(y_test, y_pred),
                },
    'n_train':len(X_train),
}


#保存磁盘
joblib.dump(bundel,os.path.join(base,'esol_rf_model.joblib'))

#验证
loaded = joblib.load(os.path.join(base, 'esol_rf_model.joblib'))
print('\n存完立刻读回验证:')
print('  原模型预测 :', model.predict(X_test[:3]))
print('  读回后预测 :', loaded['model'].predict(X_test[:3]))
