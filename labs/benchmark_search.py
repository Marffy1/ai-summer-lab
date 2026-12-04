import time

size = 1_000_000
print(f"正在你的 M5 Pro 上生成包含 {size:,} 条基因记录的数据库...")

# 用 List（列表）存 100 万条基因编号
gene_list = [f"GENE_{i}" for i in range(size)]

# 用 Dict（字典/哈希表）存同样 100 万条基因编号及对应功能
gene_dict = {f"GENE_{i}": f"Protein_Function_{i}" for i in range(size)}

# 设定“最坏情况”：我们要找的目标刚好压在最底下（第 999,999 号）
target = f"GENE_{size - 1}"
rounds = 100

# 测试 1：在 List 中查找 100 次（复杂度 O(n)）
start = time.perf_counter()
for _ in range(rounds):
    found = target in gene_list
list_time = time.perf_counter() - start

# 测试 2：在 Dict 中查找 100 次（复杂度 O(1)）
start = time.perf_counter()
for _ in range(rounds):
    found = target in gene_dict
dict_time = time.perf_counter() - start

safe_dict_time = max(dict_time, 1e-9)

print(f"\n查找 {rounds} 次目标 '{target}' 的真实耗时对比：")
print(f"List 列表 O(n) 耗时: {list_time:.6f} 秒")
print(f"Dict 字典 O(1) 耗时: {dict_time:.6f} 秒")
print(f"震撼结论：Dict 比 List 快了约 {list_time / safe_dict_time:,.0f} 倍！")
