import json
import urllib.request

from first_api_call import load_api_key

MODEL_NAME = "gemini-3.5-flash-lite"

# 复习第 3 课 COMP9123：这是我们本地的 O(1) 哈希表精确化学数据库！
ELEMENTS_DB = {
    "H": {"chinese_name": "氢", "atomic_mass": 1.008},
    "O": {"chinese_name": "氧", "atomic_mass": 15.999},
    "C": {"chinese_name": "碳", "atomic_mass": 12.011},
    # 👇 TODO 3（发挥你的化学专业！）：
    # 请在这里再补充 2 个你喜欢的化学元素，例如 "Na"（钠，22.990）和 "Cl"（氯，35.453）
    "Na": {"chinese_name":"钠", "atomic_mass":22.990},
    "Cl": {"chinese_name":"氯", "atomic_mass":35.453}
}


def get_element_info(symbol):
    """这是藏在本地电脑上的“工具函数”，大模型自己跑不了，必须由我们的 Python 帮它跑"""
    info = ELEMENTS_DB.get(symbol)
    if info:
        return {"found": True, "symbol": symbol, **info}
    return {"found": False, "error": f"本地数据库暂未收录元素 {symbol}"}


def call_gemini_with_tools(contents):
    api_key = load_api_key()
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL_NAME}:generateContent"
    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": api_key,
    }

    # 给大模型递上的“工具说明书（Tool Declaration）”
    tools_menu = [
        {
            "functionDeclarations": [
                {
                    "name": "get_element_info",
                    "description": "根据化学元素符号查询本地精确数据库的中文名和精确相对原子质量",
                    "parameters": {
                        "type": "OBJECT",
                        "properties": {
                            "symbol": {
                                "type": "STRING",
                                "description": "标准化学元素符号，例如 H, O, C, Na, Cl"
                            }
                        },
                        "required": ["symbol"]
                    }
                }
            ]
        }
    ]

    payload = {
        "systemInstruction": {
            "parts": [{"text": "你是严谨的化学助手。涉及任何元素相对原子质量时，必须先调用 get_element_info 工具查询精确值，严禁凭记忆估算！"}]
        },
        "contents": contents,
        "tools": tools_menu,
        "generationConfig": {"temperature": 0.0}
    }

    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST"
    )
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


def main():
    # 你可以在完成 TODO 3 后，把下面的 H2O 改成 NaCl 或 CO2 测试一下！
    user_question = "请帮我查一下组成食盐 NaCl 的各个元素的精确相对原子质量，并计算 NaCl 的精确相对分子质量。"
    print(f"👤 用户提问：{user_question}\n")

    # 第 1 轮对话：把问题和工具菜单发给大模型
    conversation = [{"role": "user", "parts": [{"text": user_question}]}]
    turn1_response = call_gemini_with_tools(conversation)
    model_parts = turn1_response["candidates"][0]["content"]["parts"]

    # 检查大模型是不是发回了“呼叫工具的纸条（functionCall）”
    function_calls = [p["functionCall"] for p in model_parts if "functionCall" in p]

    if not function_calls:
        print("🤖 大模型没有调用工具，直接回复了：")
        print(model_parts[0].get("text"))
        return

    print(f"📡 【第 1 轮回包】大模型拒绝瞎猜，主动发出了 {len(function_calls)} 条工具调用指令：")
    conversation.append({"role": "model", "parts": model_parts})

    # 你的 Python 士兵开始在本地干活，并把所有查询铁证打包
    tool_response_parts = []
    for fc in function_calls:
        func_name = fc["name"]
        func_args = fc["args"]
        print(f"   -> 军师指令：调用 {func_name}({func_args})")

        if func_name == "get_element_info":
            # 安全核验（INFO5995）：只允许执行白名单里我们认可的函数！
            local_result = get_element_info(func_args["symbol"])
            print(f"   <- 本地 O(1) 字典查得铁证：{local_result}")
            tool_response_parts.append({
                "functionResponse": {
                    "name": func_name,
                    "response": local_result
                }
            })

    # 第 2 轮对话：把本地查出来的铁证寄回给大模型，让它拼出最终人话回答！
    conversation.append({"role": "user", "parts": tool_response_parts})
    print("\n🚀 正在把本地查询铁证寄回给大模型做最终汇总...\n")
    turn2_response = call_gemini_with_tools(conversation)
    final_answer = turn2_response["candidates"][0]["content"]["parts"][0]["text"]

    print("=" * 50)
    print("🧪 【最终零幻觉回答】")
    print(final_answer)
    print("=" * 50)


if __name__ == "__main__":
    main()
