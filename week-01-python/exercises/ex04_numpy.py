"""
Week 1 · 练习 4 — NumPy 基础
需要先安装: conda install numpy (应已包含在 environment.yml 中)
"""

import numpy as np

# ============================================================
# 第 1 组：创建数组
# ============================================================

def ex01_create_arrays():
    """1. 创建以下数组并返回一个字典：
    - 'zeros': 形状 (3,4) 的全零数组
    - 'ones': 形状 (5,) 的全 1 数组
    - 'range': 0 到 99 的一维数组
    - 'even': 0~98 中的所有偶数（一维）
    - 'identity': 4×4 单位矩阵
    """
    # TODO
    arr_zero = np.zeros((3,4))
    arr_one = np.ones((5,))
    arr_range = np.arange(100)
    arr_even = np.arange(0,100,2)
    arr_identity = np.eye(4)

    return {
        'zeros': arr_zero,
        'ones': arr_one,
        'range': arr_range,
        'even': arr_even,
        'identity': arr_identity,
    }


def ex02_linspace():
    """2. 用 np.linspace 创建从 -5 到 5 等间距的 21 个点，返回数组。"""
    # TODO
    res = np.linspace(-5,5,21)
    return res
    pass


# ============================================================
# 第 2 组：索引与切片
# ============================================================

def ex03_slice_matrix(arr):
    """3. 输入一个 2D numpy 数组，返回：
    - 第一行
    - 最后一列
    - 左上角 2×2 子矩阵
    以元组 (first_row, last_col, top_left_2x2) 返回。"""
    # TODO
    first_line = arr[0]
    last_line = arr[:,-1]
    top_left2 = arr[:2,:2]
    return (first_line,last_line,top_left2)
    pass


def ex04_boolean_indexing(arr, threshold):
    """4. 返回数组中所有大于 threshold 的元素（一维数组）。"""
    # TODO
    return arr[arr > threshold]
    pass


def ex05_replace_negatives(arr):
    """5. 把数组中所有负数替换为 0，返回新数组（不修改原数组）。"""
    # TODO
    new_arr = arr.copy()
    new_arr[new_arr < 0 ] = 0
    return new_arr
# return np.where(arr<0,0,arr)
    pass


# ============================================================
# 第 3 组：运算与广播
# ============================================================

def ex06_normalize_column(arr):
    """6. 输入 (m, n) 数组，对每一列做 Z-score 标准化：
    z = (x - mean) / std。返回标准化后的数组。如果 std=0，该列保持不变。"""
    # TODO
    mean = np.mean(arr,axis=0)
    std = np.std(arr,axis=0)
    std_safe = np.where(std==0,1,std)
    z = (arr - mean) / std_safe
    return np.where(std==0,arr,z)
    pass


def ex07_euclidean_distance(a, b):
    """7. 计算两个向量的欧几里得距离（不用循环，用 NumPy 向量化运算）。
    d = sqrt(sum((a_i - b_i)²))"""
    # TODO
    return np.sqrt(np.sum((a - b) ** 2))
    pass


def ex08_broadcast_add(arr, v):
    """8. 输入 (m, n) 数组 arr 和长度为 n 的向量 v，把 v 加到 arr 的每一行上。
    利用广播返回结果。"""
    # TODO
    return arr + v
    pass


# ============================================================
# 第 4 组：数学与统计
# ============================================================

def ex09_matrix_multiply(A, B):
    """9. 矩阵乘法 A @ B。自己检查形状是否兼容，不兼容时返回 None。"""
    # TODO
    if A.shape[1] != B.shape[0]:
        return None
    return A @ B
    pass


def ex10_correlation_matrix(data):
    """10. 输入 (n_samples, n_features) 的 NumPy 数组，计算特征之间的相关系数矩阵。
    用 np.corrcoef，注意它期望每行是一个变量——你需要先转置。
    返回 (n_features, n_features) 的矩阵。"""
    # TODO
    return np.corrcoef(data.T)
    pass


def ex11_softmax(x):
    """11. 计算 Softmax 函数：softmax(x_i) = exp(x_i) / sum(exp(x))。
    实现数值稳定的版本（减去最大值防溢出）：exp(x - max(x)) / sum(exp(x - max(x)))"""
    # TODO
    x = x - np.max(x)
    return np.exp(x) / np.sum(np.exp(x))
    
    pass


# ============================================================
# 第 5 组：实际数据模拟
# ============================================================

def ex12_generate_molecular_data(n_molecules=100, n_features=5, seed=42):
    """12. 生成模拟分子描述符数据：
    - 用 seed 固定随机种子
    - 返回 (n_molecules, n_features) 的数组，值服从标准正态分布
    - 同时返回对应的模拟"logS 溶解度"标签：用第一列 × 2.0 + 第二列 × (-1.5) + 噪声(0, 0.1)
    """
    # TODO
    np.random.seed(seed)
    X = np.random.randn(n_molecules,n_features)
    noise = np.random.normal(0,0.1,n_molecules)
    y = X[:,0] *2 + X[:,1] * (-1.5) + noise
    return X,y
    pass


# ============================================================
# 自测
# ============================================================
if __name__ == '__main__':
    print("=== 创建数组 ===")
    r = ex01_create_arrays()
    for k, v in r.items():
        print(f"  {k}: shape={v.shape}, dtype={v.dtype}")

    print(f"\nex02_linspace: {ex02_linspace()}")

    print("\n=== 索引与切片 ===")
    test_arr = np.arange(12).reshape(3, 4)
    print(f"  原数组:\n{test_arr}")
    first, last, tl = ex03_slice_matrix(test_arr)
    print(f"  first row: {first}")
    print(f"  last col: {last}")
    print(f"  top-left 2x2:\n{tl}")

    print(f"\nex04_boolean_indexing (>5): {ex04_boolean_indexing(np.array([1,6,3,8,2,9]), 5)}")
    print(f"ex05_replace_negatives: {ex05_replace_negatives(np.array([-1, 3, -5, 7]))}")

    print("\n=== 运算与广播 ===")
    data = np.array([[1.0, 10.0], [2.0, 20.0], [3.0, 30.0]])
    print(f"ex06 normalized:\n{ex06_normalize_column(data)}")
    print(f"ex07 distance: {ex07_euclidean_distance(np.array([0,0,0]), np.array([3,4,0])):.4f}")  # 应为 5.0
    print(f"ex08 broadcast_add:\n{ex08_broadcast_add(np.ones((3,2)), np.array([10,100]))}")

    print("\n=== 数学与统计 ===")
    A = np.array([[1,2],[3,4]])
    B = np.array([[5,6],[7,8]])
    print(f"ex09 matrix multiply:\n{ex09_matrix_multiply(A, B)}")
    print(f"ex09 bad shapes: {ex09_matrix_multiply(np.ones((2,3)), np.ones((2,3)))}")
    print(f"ex10 correlation:\n{ex10_correlation_matrix(data)}")
    print(f"ex11 softmax([1,2,3]): {ex11_softmax(np.array([1.0,2.0,3.0]))}")  # 和应为 1.0

    print("\n=== 模拟数据 ===")
    X, y = ex12_generate_molecular_data(10, 5)
    print(f"  X shape: {X.shape}, y shape: {y.shape}")
    print(f"  y[:5]: {y[:5]}")
