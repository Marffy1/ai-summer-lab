from first_api_call import ask_gemini

prompt = "请给一个面向12岁孩子的植物细胞科普小游戏起 1 个创意名字，并写 1 句广告语。"
sys_role = "你是创意产品命名专家，只输出名字和1句广告语，不要废话。"

print("--- ❄️ 冰点模式 Temperature = 0.0（连测 2 次，看是否几乎一模一样）---")
for i in range(1, 3):
    _, text, _ = ask_gemini(prompt, sys_role, temperature=0.0)
    print(f"[第{i}次]: {text.strip()}\n")

print("--- 🔥 高温模式 Temperature = 1.6（连测 2 次，看脑洞有多放飞）---")
for i in range(1, 3):
    _, text, _ = ask_gemini(prompt, sys_role, temperature=1.6)
    print(f"[第{i}次]: {text.strip()}\n")
