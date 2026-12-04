import json

# 模拟未来 AI API 返回的嵌套 JSON 数据（一棵化学生物信息树）
lab_data = {
    "course": "BioChem AI Lab",
    "molecules": [
        {
            "name": "Water",
            "formula": "H2O",
            "atoms": ["H", "H", "O"],
            "properties": {"state": "liquid", "boiling_point_c": 100}
        },
        {
            "name": "Glucose",
            "formula": "C6H12O6",
            "atoms": ["C", "H", "O"],
            "properties": {"state": "solid", "role": "cell energy"}
        }
    ]
}

# 打印带缩进的树状 JSON 结构，肉眼观察它的父子层级
print("=== 完整 JSON 树结构 ===")
print(json.dumps(lab_data, indent=2, ensure_ascii=False))
print("\n=== 开始剥洋葱提取叶子节点 ===")

# 示例 目标 A：取出水 (Water) 的沸点 100
water_bp = lab_data["molecules"][0]["properties"]["boiling_point_c"]
print("目标 A - 水的沸点:", water_bp)

# 你的任务 1（目标 B）：删掉下面两行开头的 # 号，把 ??? 改成正确代码，取出 Glucose 的化学式 "C6H12O6"
glucose_formula = lab_data["molecules"][1]["formula"]
print("目标 B - 葡萄糖化学式:", glucose_formula)

# 你的任务 2（目标 C）：删掉下面两行开头的 # 号，把 ??? 改成正确代码，取出 Glucose 的第 3 个原子 "O"
third_atom = lab_data["molecules"][1]["atoms"][2]
print("目标 C - 葡萄糖第3个原子:", third_atom)
