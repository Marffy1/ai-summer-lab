import math


def cosine_similarity(vec_a, vec_b):
    """手写余弦相似度公式：COMP5310 核心数学算法！"""
    if len(vec_a) != len(vec_b):
        raise ValueError("两个向量的维度必须完全一致！")

    dot_product = 0.0
    sum_sq_a = 0.0
    sum_sq_b = 0.0

    # 👇 TODO 1（专项练习：什么时候必须用 range()？）：
    # 我们需要拿着同一个位置编号 i，同时取出 vec_a[i] 和 vec_b[i] 配对计算！
    # 请在下面写一个 for i in range(len(vec_a)): 循环，并在循环体内完成 3 行累加：
    #   dot_product += vec_a[i] * vec_b[i]
    #   sum_sq_a += vec_a[i] ** 2
    #   sum_sq_b += vec_b[i] ** 2
    for i in range(len(vec_a)):
        dot_product += vec_a[i] * vec_b[i]
        sum_sq_a += vec_a[i] ** 2
        sum_sq_b += vec_b[i] ** 2



    # 👇 TODO 2（专项练习：Python 点语法箱子.工具()）：
    # 请用 math 工具箱里的 sqrt() 工具，分别算出 sum_sq_a 和 sum_sq_b 的平方根，
    # 赋值给 norm_a 和 norm_b（把下面两行的 0.0 替换掉）：
    norm_a = 0.0
    norm_b = 0.0

    norm_a = math.sqrt(sum_sq_a)
    norm_b = math.sqrt(sum_sq_b)

    if norm_a == 0 or norm_b == 0:
        return 0.0

    return dot_product / (norm_a * norm_b)


if __name__ == "__main__":
    # 用 3 维人工坐标模拟语义空间：[生物属性, 能量属性, 编程属性]
    query_vec = [0.92, 0.88, 0.01]  # 代表提问："细胞发电厂"

    concepts = [
        {"name": "线粒体 (Mitochondria)", "vec": [0.95, 0.90, 0.02]},
        {"name": "叶绿体 (Chloroplast)", "vec": [0.93, 0.75, 0.01]},
        {"name": "Python 循环 (Loop)", "vec": [0.01, 0.05, 0.98]},
    ]

    print("🧭 正在计算提问「细胞发电厂」与各概念的余弦相似度：\n")

    # 仔细观察下面这行 for 循环：为什么这里【没有】用 range()？
    # 因为我们只需要直接拿出每个 item 字典本身，根本用不到编号！
    for item in concepts:
        score = cosine_similarity(query_vec, item["vec"])
        print(f"  - 与「{item['name']}」的相似度 = {score:.4f}")
