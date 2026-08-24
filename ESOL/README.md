# ESOL 溶解度预测

用机器学习（随机森林）预测小分子的水溶性（logS）。

## 项目内容

| 文件 | 作用 |
|------|------|
| `train_model.py` | 主流程：读数据 → 训练随机森林 → 评估 R² → 画散点图 |
| `esol_explore.py` | 白盒探索：特征重要性 + 单棵决策树可视化 |
| `esol_tune.py` | 调参演示：max_depth / n_estimators 对结果的影响 |
| `esol_error_analysis.py` | 误差分析：预测最差的分子有什么特征 |
| `delaney_solubility_with_descriptors.csv` | 数据（1144 个分子的 4 个描述符 + logS）|

## 环境

conda 环境：`nanobody-aidd`

```bash
conda activate nanobody-aidd
pip install -r requirements.txt
```

## 运行

```bash
python train_model.py
```

## 结果

- **测试 R² = 0.886**（解释了 88.6% 的溶解度波动）
- 中位误差 0.37 logS（一半分子误差 < 0.37）
- **最重要特征：MolLogP（亲脂性）**，重要性 0.82
- 局限：对 logS 极端的分子（特别好溶 / 特别难溶）预测偏差大，训练集中这类样本较少

## 一句话流程

```
CSV(1144×5) → X(特征) / y(logS) → 切分训练测试 → RandomForest → 预测 → R²=0.886
```
