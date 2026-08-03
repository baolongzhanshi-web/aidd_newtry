"""
Week 1 · 练习 2 — 函数、列表、字典、推导式
"""

# ============================================================
# 第 1 组：函数
# ============================================================

def ex01_factorial(n):
    """1. 用递归实现阶乘 n!。n=0 时返回 1。"""
    # TODO
    if n == 0:
        return 1
    return n * ex01_factorial(n-1)



def ex02_gc_content(dna):
    """2. 计算 DNA 序列的 GC 含量（G和C占总碱基的比例），返回 0.0~1.0 之间的小数。
    忽略大小写（'a' 等同于 'A'）。"""
    # TODO
    dna = dna.upper()
    total = len(dna)
    if total == 0:
        return 0.0
    sum_C = 0
    sum_G = 0
    for ch in dna:
        if ch == 'C':
            sum_C +=1
        elif ch == 'G':
            sum_G +=1
    return float((sum_C + sum_G) / total)
#或者可以直接用 return (dna.count('G') + dna.count('C') / total)   用内置.count()



def ex03_molecular_weight(formula_dict):
    """3. 输入一个原子计数字典 {'C':6, 'H':12, 'O':6}（如葡萄糖），
    返回近似分子量。原子质量：C=12, H=1, O=16, N=14, S=32, P=31。
    例如葡萄糖应返回 6*12 + 12*1 + 6*16 = 180。"""
    # TODO
    message = {'C':12,'H':1,'O':16,'N':14,'S':32,'P':31}
    total = 0 
    for char,count in formula_dict.items():
        total += message[char] * count
    return total

    pass


def ex04_normalize(numbers):
    """4. Min-Max 归一化：把列表中的数映射到 [0, 1] 区间。
    formula: (x - min) / (max - min)。处理 max == min 的情况（返回全 0.5 列表）。
    返回新列表。"""
    # TODO
    max_num = max(numbers)
    min_num = min(numbers)
    if max_num == min_num:
        return [0.5] * len(numbers)
    return [(x - min_num) / (max_num - min_num) for x in numbers]

    pass


# ============================================================
# 第 2 组：列表操作
# ============================================================

def ex05_unique_sorted(lst):
    """5. 返回列表去重并升序排序后的结果。不要用 set()——自己用循环去重。"""
    # TODO
    hash_dict = {}
    for i in lst:
        if i not in hash_dict:
            hash_dict[i] = 1
        res = list(hash_dict.keys())

    n = len(res)
    for round in range(n-1):
        j = 0
        while j < n-1-round:
            if res[j] > res[j+1]:
                res[j],res[j+1] = res[j+1],res[j]
            j +=1
    return res
            


def ex06_running_average(lst):
    """6. 给定数字列表，返回每个位置的"前 n 个数的平均值"列表（n≥1）。
    例如 [1,2,3,4,5] → [1.0, 1.5, 2.0, 2.5, 3.0]"""
    # TODO
    res=[]
    total = 0 
    for i in range(0,len(lst)):
        total += lst[i]
        size = i + 1
        res.append(total/size)
    return res 
    pass


def ex07_find_duplicates(lst):
    """7. 找出列表中所有出现超过一次的元素，返回列表（去重，顺序无所谓）。
    例如 [1,2,2,3,3,3,4] → [2, 3]"""
    # TODO
    count_dict = {}
    for num in lst:
        count_dict[num] = count_dict.get(num,0) + 1
    res = []
    for k,v in count_dict.items():
        if v > 1:
            res.append(k)
    return res

    pass


# ============================================================
# 第 3 组：字典
# ============================================================

def ex08_char_frequency(s):
    """8. 统计字符串中每个字符出现的次数（区分大小写），返回字典。"""
    # TODO
    count_dict = {}
    for char in s:
        count_dict[char] = count_dict.get(char,0) + 1
    return count_dict
    pass


def ex09_invert_dict(d):
    """9. 翻转字典的键值对。如果值重复，把对应的键放入列表。
    例如 {'a':1, 'b':2, 'c':1} → {1:['a','c'], 2:['b']}"""
    # TODO
    fold_dict = {}
    for k,v in d.items():
        if v not in fold_dict:
            fold_dict[v] = [k]
        else:
            fold_dict[v].append(k)
    return fold_dict
    pass


def ex10_amino_acid_mass(sequence):
    """10. 输入氨基酸序列（单字母），返回总分子量。
    简化质量表（Da）：
    A=89, C=121, D=133, E=147, F=165, G=75, H=155, I=131, K=146,
    L=131, M=149, N=132, P=115, Q=146, R=174, S=105, T=119,
    V=117, W=204, Y=181
    遇到非法字符返回 -1。"""
    # TODO
    message = {'A': 89, 'C': 121, 'D': 133, 'E': 147, 'F': 165, 'G': 75, 'H': 155, 'I': 131, 'K': 146,
               'L': 131, 'M': 149, 'N': 132, 'P': 115, 'Q': 146, 'R': 174, 'S': 105, 'T': 119,
               'V': 117, 'W': 204, 'Y': 181}
    total = 0
    for ch in sequence:
        if ch not in message:
            return -1
        total += message[ch]
    return total


# ============================================================
# 第 4 组：推导式
# ============================================================

def ex11_squares(n):
    """11. 用列表推导式生成 1², 2², ..., n²"""
    # TODO
    return [x*x for x in range(1,n+1)]
    pass


def ex12_filter_even(lst):
    """12. 用列表推导式过滤出所有偶数"""
    # TODO
    return [x for x in lst if x % 2 == 0]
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
