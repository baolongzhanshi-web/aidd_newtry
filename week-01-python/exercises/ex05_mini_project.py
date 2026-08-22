"""
Week 1 · 练习 5 — 迷你项目：读 CSV、写函数、画图
这是 Week 1 的综合练习，模拟一个迷你数据处理流程。

任务：给定一个化合物活性数据 CSV，完成：
  1. 读取数据
  2. 数据清洗（处理缺失值、异常值）
  3. 基本统计
  4. 可视化（直方图 + 散点图）
  5. 写分析结论
"""

import csv
import os

# 如果画图报错，先运行: conda install matplotlib
try:
    import matplotlib.pyplot as plt
    HAS_MPL = True
except ImportError:
    HAS_MPL = False
    print("⚠ matplotlib 未安装。运行: conda install matplotlib")


# ============================================================
# Step 1：创建示例数据
# ============================================================

def create_sample_data(filepath):
    """生成一个模拟的化合物活性 CSV，用于练习。"""
    headers = ['compound_id', 'mw', 'logP', 'hbd', 'hba', 'ic50_nM']
    rows = [
        ['CMP001', 180.2, 0.5, 2, 4, 12.3],
        ['CMP002', 342.4, 2.1, 1, 6, 45.7],
        ['CMP003', 256.3, 1.2, 3, 3, 8.9],
        ['CMP004', 410.5, 3.5, 0, 8, 230.0],
        ['CMP005', 298.4, 1.8, 2, 5, 33.1],
        ['CMP006', 0.0, 0.0, 0, 0, -99],           # 异常行：mw=0, ic50 为负
        ['CMP007', 315.3, None, 2, 4, 18.5],        # 缺失 logP
        ['CMP008', 275.2, 1.0, 1, 3, 10.2],
        ['CMP009', 450.1, 4.2, 0, 9, 520.0],
        ['CMP010', 388.6, 2.9, 1, 7, 67.3],
        ['CMP011', 195.1, 0.3, 3, 2, 5.1],
        ['CMP012', 500.2, 5.0, 0, 10, 890.0],
        ['CMP013', 320.0, 1.5, 2, 4, 22.4],
        ['CMP014', 410.0, 3.2, 1, 8, 180.0],
        ['CMP015', 260.7, 1.1, 2, 3, 15.0],
    ]
    with open(filepath, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)
    print(f"✓ 已生成示例数据: {filepath} ({len(rows)} 行)")
    return filepath


# ============================================================
# Step 2：读取数据（TODO）
# ============================================================

def read_data(filepath):
    """读取 CSV，返回 (headers, rows)。rows 是字典列表。
    提示：用 csv.DictReader。"""
    # TODO
    rows = []
    with open(filepath,'r',newline='') as f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames
        for row in reader:
            rows.append(row)
    return (headers,rows)
    pass


# ============================================================
# Step 3：数据清洗（TODO）
# ============================================================

def clean_data(rows):
    """清洗数据，返回干净的 rows：
    - 移除 mw <= 0 的行
    - 移除 ic50_nM <= 0 的行
    - logP 缺失时用已有 logP 的均值填充
    返回清洗后的 rows（字典列表，值已转为合适类型）。"""
    # TODO
    cleaned_data = []
    total_logp = 0
    for row in rows:
        if float(row['mw']) > 0 and float(row['ic50_nM']) > 0:
            cleaned_data.append(row)

    logP_vals = [float(r['logP']) for r in cleaned_data if r['logP'] != '']
    mean_logP = sum(logP_vals) / len(logP_vals)

    for line in cleaned_data:
        if line['logP'] == '':
            line['logP'] = mean_logP
    return cleaned_data

    pass


# ============================================================
# Step 4：基本统计（TODO）
# ============================================================

def compute_stats(rows, column):
    """计算指定列（数值型）的 count, mean, min, max, std。
    提示：可以用列表推导式收集数值。"""
    # TODO
    valus = [float(r[column]) for r in rows]
    n = len(valus)
    mean = sum(valus) / len(valus)
    max_num = max(valus)
    min_num= min(valus)
    std = (sum((x - mean)**2 for x in valus) / n) **0.5
    return (n,mean,min_num,max_num,std)
    
    
    
    
    pass


def compute_correlation(rows, col1, col2):
    """计算 col1 和 col2 之间的 Pearson 相关系数。
    公式：r = Σ((x_i - x̄)(y_i - ȳ)) / sqrt(Σ(x_i - x̄)² × Σ(y_i - ȳ)²)
    提示：用纯 Python（不用 numpy），逐步实现。"""
    # TODO
    xs = [float(r[col1]) for r in rows]
    ys = [float(r[col2]) for r in rows]
    mean_x = sum(xs) / len(xs)
    mean_y = sum(ys) / len(ys)

    up = sum((x - mean_x) * (y - mean_y) for x,y in zip(xs,ys))
    down1 = sum((x - mean_x)**2 for x in xs)
    down2 = sum((y - mean_y)**2 for y in ys)
    down = (down1 * down2) ** 0.5
    r = up / down
    return r


    pass


# ============================================================
# Step 5：可视化（TODO）
# ============================================================

def plot_histogram(rows, column, output_file='hist.png'):
    """画 histogram（直方图），标注均值和标题，保存为 output_file。"""
    if not HAS_MPL:
        print("⚠ matplotlib 未安装，跳过画图")
        return
    vals = [float(r[column]) for r in rows]
    plt.hist(vals)
    plt.axvline(sum(vals) / len(vals),color = 'r')
    plt.title(f'{column} distribution')
    plt.savefig(output_file)
    plt.close()
    # TODO: 提取数据 → plt.hist → 画均值竖线 → 保存


def plot_scatter(rows, col_x, col_y, output_file='scatter.png'):
    """画散点图，标注相关系数，保存为 output_file。"""
    if not HAS_MPL:
        print("⚠ matplotlib 未安装，跳过画图")
        return
    xs = [float(r[col_x]) for r in rows]
    ys = [float(r[col_y]) for r in rows]
    plt. scatter(xs,ys)
    plt.xlabel(col_x)
    plt.ylabel(col_y)
    plt.title(f'{col_x} vs {col_y}')
    plt.savefig(output_file)
    plt.close()
    # TODO: 提取数据 → plt.scatter → 标注 r  → 保存


# ============================================================
# Step 6：结论（TODO）
# ============================================================

def write_conclusion(stats_dict, corr, output_file='conclusion.txt'):
    """根据统计结果写一段分析结论，写入文件。
    至少包括：样本量、各列均值±std、最大相关变量对、可能的局限。"""
    # TODO
    pass


# ============================================================
# 主流程
# ============================================================
if __name__ == '__main__':
    data_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
    os.makedirs(data_dir, exist_ok=True)
    csv_path = os.path.join(data_dir, 'compound_activity.csv')

    # 1. 生成数据
    create_sample_data(csv_path)

    # 2. 读取
    headers, rows = read_data(csv_path)
    print(f"  原始行数: {len(rows)}")

    # 3. 清洗
    clean = clean_data(rows)
    print(f"  清洗后行数: {len(clean)}")

    # 4. 统计
    for col in ['mw', 'logP', 'ic50_nM']:
        s = compute_stats(clean, col)
        print(f"  {col}: {s}")

    corr_mw_ic50 = compute_correlation(clean, 'mw', 'ic50_nM')
    corr_logp_ic50 = compute_correlation(clean, 'logP', 'ic50_nM')
    print(f"  corr(mw, ic50) = {corr_mw_ic50:.3f}")
    print(f"  corr(logP, ic50) = {corr_logp_ic50:.3f}")

    # 5. 画图
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'results')
    os.makedirs(out_dir, exist_ok=True)
    plot_histogram(clean, 'ic50_nM', os.path.join(out_dir, 'hist_ic50.png'))
    plot_scatter(clean, 'mw', 'ic50_nM', os.path.join(out_dir, 'scatter_mw_ic50.png'))

    # 6. 结论
    write_conclusion(
        {c: compute_stats(clean, c) for c in ['mw', 'logP', 'ic50_nM']},
        {'mw_ic50': corr_mw_ic50, 'logP_ic50': corr_logp_ic50},
        os.path.join(out_dir, 'conclusion.txt')
    )

    print("\n✓ 迷你项目流程跑通！（部分 TODO 待你实现）")
