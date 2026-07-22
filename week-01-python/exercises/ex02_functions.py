"""
Week 1 · 练习 2 — 函数、列表、字典、推导式
"""

# ============================================================
# 第 1 组：函数
# ============================================================

def ex01_factorial(n):
    """1. 用递归实现阶乘 n!。n=0 时返回 1。"""
    # TODO
    pass


def ex02_gc_content(dna):
    """2. 计算 DNA 序列的 GC 含量（G和C占总碱基的比例），返回 0.0~1.0 之间的小数。
    忽略大小写（'a' 等同于 'A'）。"""
    # TODO
    pass


def ex03_molecular_weight(formula_dict):
    """3. 输入一个原子计数字典 {'C':6, 'H':12, 'O':6}（如葡萄糖），
    返回近似分子量。原子质量：C=12, H=1, O=16, N=14, S=32, P=31。
    例如葡萄糖应返回 6*12 + 12*1 + 6*16 = 180。"""
    # TODO
    pass


def ex04_normalize(numbers):
    """4. Min-Max 归一化：把列表中的数映射到 [0, 1] 区间。
    formula: (x - min) / (max - min)。处理 max == min 的情况（返回全 0.5 列表）。
    返回新列表。"""
    # TODO
    pass


# ============================================================
# 第 2 组：列表操作
# ============================================================

def ex05_unique_sorted(lst):
    """5. 返回列表去重并升序排序后的结果。不要用 set()——自己用循环去重。"""
    # TODO
    pass


def ex06_running_average(lst):
    """6. 给定数字列表，返回每个位置的"前 n 个数的平均值"列表（n≥1）。
    例如 [1,2,3,4,5] → [1.0, 1.5, 2.0, 2.5, 3.0]"""
    # TODO
    pass


def ex07_find_duplicates(lst):
    """7. 找出列表中所有出现超过一次的元素，返回列表（去重，顺序无所谓）。
    例如 [1,2,2,3,3,3,4] → [2, 3]"""
    # TODO
    pass


# ============================================================
# 第 3 组：字典
# ============================================================

def ex08_char_frequency(s):
    """8. 统计字符串中每个字符出现的次数（区分大小写），返回字典。"""
    # TODO
    pass


def ex09_invert_dict(d):
    """9. 翻转字典的键值对。如果值重复，把对应的键放入列表。
    例如 {'a':1, 'b':2, 'c':1} → {1:['a','c'], 2:['b']}"""
    # TODO
    pass


def ex10_amino_acid_mass(sequence):
    """10. 输入氨基酸序列（单字母），返回总分子量。
    简化质量表（Da）：
    A=89, C=121, D=133, E=147, F=165, G=75, H=155, I=131, K=146,
    L=131, M=149, N=132, P=115, Q=146, R=174, S=105, T=119,
    V=117, W=204, Y=181
    遇到非法字符返回 -1。"""
    # TODO
    pass


# ============================================================
# 第 4 组：推导式
# ============================================================

def ex11_squares(n):
    """11. 用列表推导式生成 1², 2², ..., n²"""
    # TODO
    pass


def ex12_filter_even(lst):
    """12. 用列表推导式过滤出所有偶数"""
    # TODO
    pass


# ============================================================
# 自测
# ============================================================
if __name__ == '__main__':
    print("=== 函数 ===")
    for n in [0, 5, 10]:
        print(f"ex01_factorial({n}) = {ex01_factorial(n)}")
    for seq in ["ATCG", "aaaaGGGG", "atatat"]:
        print(f"ex02_gc_content('{seq}') = {ex02_gc_content(seq):.3f}")
    glucose = {'C': 6, 'H': 12, 'O': 6}
    print(f"ex03_molecular_weight({glucose}) = {ex03_molecular_weight(glucose)}")
    print(f"ex04_normalize([1,2,3,4,5]) = {ex04_normalize([1,2,3,4,5])}")

    print("\n=== 列表操作 ===")
    print(f"ex05_unique_sorted([3,1,2,3,1,4]) = {ex05_unique_sorted([3,1,2,3,1,4])}")
    print(f"ex06_running_average([1,2,3,4,5]) = {ex06_running_average([1,2,3,4,5])}")
    print(f"ex07_find_duplicates([1,2,2,3,3,3,4]) = {ex07_find_duplicates([1,2,2,3,3,3,4])}")

    print("\n=== 字典 ===")
    print(f"ex08_char_frequency('bioinformatics') = {ex08_char_frequency('bioinformatics')}")
    print(f"ex09_invert_dict({{'a':1,'b':2,'c':1}}) = {ex09_invert_dict({'a':1,'b':2,'c':1})}")
    print(f"ex10_amino_acid_mass('AGK') = {ex10_amino_acid_mass('AGK')}")
    print(f"ex10_amino_acid_mass('AGX') = {ex10_amino_acid_mass('AGX')}")

    print("\n=== 推导式 ===")
    print(f"ex11_squares(10) = {ex11_squares(10)}")
    print(f"ex12_filter_even([1,2,3,4,5,6]) = {ex12_filter_even([1,2,3,4,5,6])}")
