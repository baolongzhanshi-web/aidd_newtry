"""
Week 1 · 练习 1 — Python 基础：变量、条件、循环
每个练习在 `# TODO:` 下方写你的代码，运行 `python ex01_basics.py` 查看结果。
"""

# ============================================================
# 第 1 组：变量与类型
# ============================================================

def ex01_hello():
    """1. 打印 'Hello, AIDD!'"""
    # TODO
    print('hello aidd!')
    pass


def ex02_variables():
    """2. 创建三个变量：名字(name, str)、年龄(age, int)、身高(height_cm, float)，打印 '我叫{name}，{age}岁，身高{height_cm}cm'"""
    # TODO
    name = 'baolongzhanshi'
    age = int(21)
    height_cm = float(180.66)
    print(f'我叫{name},年龄{age},身高是{height_cm}')

    pass


def ex03_types():
    """3. 用 type() 打印出 42, 3.14, 'AIDD', True, [1,2,3] 各自的类型"""
    # TODO
    print(type(42))
    print(type(3.14))
    print(type('aidd'))
    print(type(True))
    print(type([1,2,3]))
    pass


# ============================================================
# 第 2 组：条件判断
# ============================================================

def ex04_even_odd(n):
    """4. 判断 n 是奇数还是偶数，返回 'even' 或 'odd'"""
    # TODO
    if n % 2 == 0:
        return 'even'
    else:
        return 'odd'
    pass


def ex05_grade(score):
    """5. 分数转等级：>=90 → 'A', >=80 → 'B', >=70 → 'C', >=60 → 'D', 否则 'F'"""
    # TODO
    if score >= 90:
        return 'A'
    elif 80<=score<90:
        return 'B'
    elif 70<=score<80:
        return 'C'
    elif 60<=score<70:
        return 'D'
    else:
        return 'F'
    pass


def ex06_is_valid_smiles(s):
    """6. 判断一个字符串是否是合法 SMILES 格式（简化版：只检查是否包含 C 和至少一个字母，且不以数字开头）。
    返回 True 或 False。""" 
    # TODO
    if len(s) == 0 :
        return False
    if s[0].isdigit():
        return False
    have_c = False
    have_letter = False
    for let in s:
        if let == 'C':
            have_c = True
        if let.isalpha():
            have_letter = True
    return have_c and have_letter


    pass


# ============================================================
# 第 3 组：循环
# ============================================================

def ex07_sum_1_to_n(n):
    """7. 用 for 循环计算 1 + 2 + ... + n，返回结果"""
    # TODO
    toal = 0
    i = 0
    while i<=n:
        toal+=i
        i+=1
    return toal

    
    pass


def ex08_fizzbuzz(n):
    """8. 返回 1 到 n 的 FizzBuzz 列表：
    3的倍数 → 'Fizz'，5的倍数 → 'Buzz'，同时是3和5的倍数 → 'FizzBuzz'，否则 → 数字本身"""
    # TODO
    result = []
    for i in range(1,n+1):
        if i % 3 == 0 and i % 5 == 0:
            result.append('FizzBuzz')
        elif i % 3 == 0:
            result.append('Fizz')
        elif i % 5 == 0:
            result.append('Buzz')
        else:
            result.append(i)
    return result
    
        
        
        

    pass


def ex09_fibonacci(n):
    """9. 返回前 n 个斐波那契数的列表。F(0)=0, F(1)=1, F(n)=F(n-1)+F(n-2)"""
    # TODO
    result = []
    if n >= 0:
        result.append(0)
    if n >= 1:
        result.append(1)
    temp_1 = 0
    temp_2 = 1
    if n >= 2:
        for i in range(2,n+1):
            next_num = temp_1 + temp_2
            result.append(next_num)
            temp_1 = temp_2
            temp_2 = next_num
    return result

    pass


# ============================================================
# 第 4 组：字符串
# ============================================================

def ex10_reverse_string(s):
    """10. 反转字符串（不用 [::-1]，自己用循环实现）"""
    # TODO
    res = ''
    for i in range(len(s)-1,-1,-1):
        res +=s[i]
    return res
    pass


def ex11_count_bases(dna):
    """11. 统计 DNA 序列中 A, T, C, G 各出现多少次，返回字典 {'A': n, 'T': n, 'C': n, 'G': n}"""
    # TODO
    dna_dict = {'A':0,
                'T':0,
                'C':0,
                'G':0}
    for ch in dna:
        if ch in dna_dict:
            dna_dict[ch]+=1
    return dna_dict

    pass


def ex12_is_palindrome(s):
    """12. 判断字符串是否是回文（忽略大小写和空格）。'A man a plan a canal Panama' → True"""
    # TODO
    s = s.replace(' ', '').lower()
    left = 0
    right = len(s)-1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -=1
    return True
    pass


# ============================================================
# 自测：运行后看输出
# ============================================================
if __name__ == '__main__':
    print("=== 变量与类型 ===")
    ex01_hello()
    ex02_variables()
    ex03_types()

    print("\n=== 条件判断 ===")
    for n in [7, 12]:
        print(f"ex04_even_odd({n}) = {ex04_even_odd(n)}")
    for s in [95, 82, 67, 45]:
        print(f"ex05_grade({s}) = {ex05_grade(s)}")
    for smi in ["CCO", "123", "CC(=O)O"]:
        print(f"ex06_is_valid_smiles('{smi}') = {ex06_is_valid_smiles(smi)}")

    print("\n=== 循环 ===")
    print(f"ex07_sum_1_to_n(100) = {ex07_sum_1_to_n(100)}")
    print(f"ex08_fizzbuzz(16) = {ex08_fizzbuzz(16)}")
    print(f"ex09_fibonacci(10) = {ex09_fibonacci(10)}")

    print("\n=== 字符串 ===")
    print(f"ex10_reverse_string('AIDD') = {ex10_reverse_string('AIDD')}")
    print(f"ex11_count_bases('ATCGATCG') = {ex11_count_bases('ATCGATCG')}")
    print(f"ex12_is_palindrome('A man a plan a canal Panama') = {ex12_is_palindrome('A man a plan a canal Panama')}")
