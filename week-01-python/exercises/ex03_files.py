"""
Week 1 · 练习 3 — 文件读写、异常处理
"""

import csv
import os

# ============================================================
# 第 1 组：文件读写
# ============================================================

def ex01_write_numbers(filename, n):
    """1. 把 1 到 n 写入文本文件，每行一个数字。"""
    # TODO
    with open(filename,'w') as f:
        for i in range(1,n+1):
            f.write(str(i) + '\n')
    pass


def ex02_read_sum(filename):
    """2. 读取 ex01 生成的文件，返回所有数字之和。"""
    # TODO
    total = 0
    with open(filename,'r') as f:
        for line in f:
            total += int(line.strip())
    return total
    pass


def ex03_write_csv(filename, data):
    """3. 把字典列表写入 CSV 文件。data 格式：
    [{'name':'A', 'mw':180}, {'name':'B', 'mw':342}]
    CSV 第一行是列名 name,mw"""
    # TODO
    with open(filename,'w') as f:
        header = list(data[0].keys())
        f.write(','.join(header) +'\n')
        for d in data:
            row = [str(d[h]) for h in header]
            f.write(','.join(row) +'\n')
    pass


def ex04_read_csv(filename):
    """4. 读取 CSV 文件，返回字典列表。不用 csv 模块，自己按行解析。
    例如 [{'name':'A','mw':'180'}, ...]"""
    # TODO
    with open(filename,'r') as f:
        header = f.readline().strip().split(',')
        res= []
        for line in f:
            data = line.strip().split(',')
            res.append(dict(zip(header,data)))
        return res


    pass


# ============================================================
# 第 2 组：异常处理
# ============================================================

def ex05_safe_divide(a, b):
    """5. 安全除法：返回 a / b。如果 b 为 0 或发生其他异常，返回 None 而不是崩溃。"""
    # TODO
    try:
        return a/b
    except Exception:
        return None
    pass


def ex06_safe_read(filename):
    """6. 尝试读取文件全部内容。文件不存在时返回 ''，其他异常也返回 ''。"""
    # TODO
    try:
        with open(filename,'r') as f:
            return f.read()
    except Exception:
        return ''
    pass


def ex07_parse_number(s):
    """7. 尝试把字符串转为 float；失败则转为 int；还失败则返回原字符串。"""
    # TODO
    try:
        return float(s)
    except ValueError:
        try:
            return int(s)
        except ValueError:
            return s
        
    pass


# ============================================================
# 第 3 组：综合练习 — 处理真实数据
# ============================================================

def ex08_read_fasta(filename):
    """8. 读取 FASTA 格式文件，返回 (header, sequence) 的列表。
    FASTA 格式：以 '>' 开头的行是 header，接下来的行是序列（可能跨多行）。
    例如 [('>seq1', 'ATCG'), ('>seq2', 'GGCC')]"""
    # TODO
    res = []
    current_header = None
    current_seq = ''
    with open(filename,'r') as f:
        for line in f:
            line = line.strip()
            if line.startswith('>'):
                if current_header is not None:
                    res.append((current_header,current_seq))
                current_header = line
                current_seq = ''
            else:
                current_seq +=line
        if current_header is not None:
            res.append((current_header,current_seq))
    return res
            


    pass


def ex09_filter_csv_by_threshold(input_file, output_file, column, threshold):
    """9. 读取 CSV，筛选 `column` 列数值 >= threshold 的行，写入新 CSV 文件。
    例如 filed_csv_by_threshold('data.csv', 'output.csv', 'score', 7.0)"""
    # TODO
    rows = ex04_read_csv(input_file)
    res = []
    for row in rows:
        if float(row[column]) >= threshold:
            res.append(row)

    headers = list(rows[0].keys())
    with open(output_file,'w') as f:
        f.write(','.join(headers)+'\n')
        for row in res:
            f.write(','.join([str(row[h]) for h in headers]) + '\n')

    pass


def ex10_summary_stats(filename, column):
    """10. 读取 CSV 文件，返回指定数值列的 (count, mean, min, max) 四元组。
    跳过非数值行和缺失值。如果文件不存在或列不存在，返回 (0, 0, 0, 0)。"""
    # TODO
    try:
        rows = ex04_read_csv(filename)
    except FileNotFoundError:
        return (0,0,0,0)

    if not rows or column not in rows[0]:
        return (0,0,0,0)

    values = []
    for row in rows:
        try:
            values.append(float(row[column]))
        except ValueError:
            continue
    if not values:
        return (0,0,0,0)
    n = len(values)
    return(n,sum(values)/n,min(values),max(values))


# ============================================================
# 自测
# ============================================================
if __name__ == '__main__':
    test_dir = os.path.dirname(os.path.abspath(__file__))

    print("=== 文件读写 ===")
    f1 = os.path.join(test_dir, '_test_numbers.txt')
    ex01_write_numbers(f1, 5)
    print(f"ex01: wrote 1..5 to {f1}")
    print(f"ex02: sum = {ex02_read_sum(f1)}")

    f2 = os.path.join(test_dir, '_test_data.csv')
    ex03_write_csv(f2, [{'name': 'Glucose', 'mw': 180}, {'name': 'Caffeine', 'mw': 194}])
    print(f"ex03: wrote CSV to {f2}")
    print(f"ex04: read CSV = {ex04_read_csv(f2)}")

    print("\n=== 异常处理 ===")
    print(f"ex05: 10/3 = {ex05_safe_divide(10, 3)}, 10/0 = {ex05_safe_divide(10, 0)}")
    print(f"ex06: exists = {ex06_safe_read(f1)[:30]}...")
    print(f"ex06: missing = '{ex06_safe_read('nonexistent.txt')}'")
    for s in ["3.14", "42", "hello"]:
        print(f"ex07: '{s}' → {type(ex07_parse_number(s)).__name__} = {ex07_parse_number(s)}")

    print("\n=== FASTA ===")
    fasta_file = os.path.join(test_dir, '_test.fasta')
    with open(fasta_file, 'w') as f:
        f.write(">seq1|human\nATCGATCG\n>seq2|mouse\nGGCC\nAATT\n")
    print(f"ex08: {ex08_read_fasta(fasta_file)}")

    # Clean up
    for f in [f1, f2, fasta_file]:
        if os.path.exists(f):
            os.remove(f)
    print("\n✓ 清理临时文件完成")
