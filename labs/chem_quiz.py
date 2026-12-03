# chem_quiz.py - 趣味化学生物互动小测验（仅使用 Python 标准库）

# 题库：列表套字典，按相同键名追加新字典即可轻松扩展题目
QUIZ_BANK = [
    {
        "question": "1. 为什么植物叶子大多是绿色的？",
        "options": {
            "A": "叶绿素吸收绿光最多",
            "B": "叶绿素主要反射绿光",
            "C": "植物把水染成了绿色",
            "D": "氮气把叶子吹绿了",
        },
        "answer": "B",
        "terms": "叶绿素 (Chlorophyll) | 光合作用 (Photosynthesis)",
        "explanation": "叶绿素主要吸收红光和蓝紫光制造养分，把不太吸收的绿光反射出来，所以叶子看起来是绿色的。",
    },
    {
        "question": "2. 烤饼干加小苏打能变蓬松，主要是产生了哪种气体？",
        "options": {
            "A": "氧气",
            "B": "氢气",
            "C": "二氧化碳",
            "D": "氮气",
        },
        "answer": "C",
        "terms": "碳酸氢钠/小苏打 (Sodium Bicarbonate) | 二氧化碳 (Carbon Dioxide)",
        "explanation": "小苏打受热分解会释放二氧化碳气体，无数小气泡把面团撑起，烤完就变得松软多孔啦。",
    },
    {
        "question": "3. 米饭在嘴里多嚼一会儿会变甜，主要是因为什么？",
        "options": {
            "A": "唾液淀粉酶把淀粉分解成麦芽糖",
            "B": "牙齿磨碎米饭释放了蔗糖",
            "C": "口腔温度让米饭自己变甜",
            "D": "米饭吸收了空气中的水蒸气",
        },
        "answer": "A",
        "terms": "唾液淀粉酶 (Salivary Amylase) | 淀粉 (Starch) | 麦芽糖 (Maltose)",
        "explanation": "淀粉本身不甜，但唾液淀粉酶像“分子剪刀”一样，把淀粉长链剪成带甜味的麦芽糖，所以越嚼越甜。",
    },
]

def get_valid_choice():
    """循环读取用户输入，直到输入合法的 A/B/C/D 选项。"""
    while True:
        choice = input("请输入你的答案 (A/B/C/D): ").strip().upper()
        if choice in ("A", "B", "C", "D"):
            return choice
        print("输入无效，请只输入 A、B、C 或 D。")

def run_quiz(questions):
    """主测验流程：逐题展示、即时判分讲解、最终汇总鼓励。"""
    score = 0
    print("=== 欢迎来到趣味化学生物小测验 ===")
    for q in questions:
        print(f"\n{q['question']}")
        for key, text in q["options"].items():
            print(f"  {key}. {text}")
        user_ans = get_valid_choice()
        # 即时判断对错并输出双语词条与通俗讲解
        if user_ans == q["answer"]:
            print("回答正确！")
            score += 1
        else:
            print(f"回答错误，正确答案是 {q['answer']}。")
        print(f"【双语词汇】{q['terms']}")
        print(f"【通俗讲解】{q['explanation']}")

    # 统计总分并按表现输出鼓励语
    total = len(questions)
    print(f"\n=== 测验结束！你的总分：{score} / {total} ===")
    if score == total:
        print("太棒了！全部答对，你是天生的化学生物小达人！")
    elif score >= total / 2:
        print("表现不错！已经掌握了不少科学原理，继续保持好奇心！")
    else:
        print("没关系，科学探索就是从好奇和试错开始的，再试一次吧！")

if __name__ == "__main__":
    run_quiz(QUIZ_BANK)
