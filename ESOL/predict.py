import joblib
import os
from rdkit import Chem
from rdkit.Chem import Descriptors

base = os.path.dirname(os.path.abspath(__file__))
bundle = joblib.load(os.path.join(base,'esol_rf_model.joblib'))

from build_dataset import smiles_process


def predict_one(smi):
    #算特征
    values = smiles_process(smi)

    #按特征顺序
    names = bundle['feature_names']
    feature_dict = dict(zip(names,values))

    #检查适用域
    for name in names:
        v = feature_dict[name]
        low = bundle['feature_min'][name]
        high = bundle['feature_max'][name]
        if v > high or v < low:
            print(f'该数据的{name}超过训练范围，结果可能偏差较大')

    #组装格式并预测

    import pandas as pd
    X_new = pd.DataFrame([feature_dict])[names]
    pred = bundle['model'].predict(X_new)[0]

    return pred


if __name__ == '__main__':
    demo = [
        ('CCO', '乙醇'),
        ('c1ccccc1', '苯'),
        ('CC(=O)Oc1ccccc1C(=O)O', '阿司匹林'),
        ('CCCCCCCCCCCCCCCC', '十六烷'),
    ]
    print('SMILES 预测演示')
    print('-' * 46)
    for smi, label in demo:
        print(f'{label:<8} {smi:<32} logS = {predict_one(smi):.3f}')
