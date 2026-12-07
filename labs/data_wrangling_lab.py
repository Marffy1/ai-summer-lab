import csv
import json
import time
import urllib.error
import urllib.request
from pathlib import Path

from first_api_call import load_api_key

MODEL_NAME = "gemini-3.5-flash-lite"

# 模拟从抖音/小红书收集到的 4 条杂乱家长评论（非结构化数据）
RAW_PARENT_COMMENTS = [
    "我家娃初二了，生物和化学一背就忘，这种互动游戏太棒了！怎么报名呀，贵不贵？",
    "小孩刚上小学四年级，怕他用AI直接抄作业变懒，如果是引导思考的倒是可以考虑试听。",
    "纯属智商税吧，免费软件那么多干嘛花钱学，自己搜搜不就行了。",
    "高一理科生家长路过，孩子想打白名单科创竞赛，老师能带做这种跨学科项目吗？价格好商量！"
]


def extract_structured_review(comment_text):
    api_key = load_api_key()
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL_NAME}:generateContent"
    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": api_key,
    }

    # 核心武器：给 AI 戴上 JSON Schema“铁皮答题卡”
    schema = {
        "type": "OBJECT",
        "properties": {
            "child_grade": {
                "type": "STRING",
                "description": "孩子年级，如小学四年级、初二、高一；如果没提到就填'未知'"
            },
            "core_pain_point": {
                "type": "STRING",
                "description": "用15字以内概括家长的核心痛点或担忧"
            },
            "sentiment": {
                "type": "STRING",
                "enum": ["positive", "neutral", "negative"]
            },
            # 👇 TODO 1（你的第一个挑战）：
            # 请仿照上面三个字段的格式，在这里补充第 4 个字段 "willingness_to_pay"
            # 要求：type 为 "INTEGER"，description 说明“付费意愿打分，1到5之间的整数，5为最高”

            "willingness_to_pay": {
                "type": "INTEGER",
                "description": "付费意愿打分，1到5之间的整数，5为最高"
            }
        },
        # 👇 别忘了把 "willingness_to_pay" 也加进下面这个 required 必填列表里！
        "required": ["child_grade", "core_pain_point", "sentiment", "willingness_to_pay"]
    }

    payload = {
        "systemInstruction": {
            "parts": [{"text": "你是数据清洗专家，请严格提取家长评论中的结构化商业信息。"}]
        },
        "contents": [
            {"parts": [{"text": f"请分析这条家长评论：{comment_text}"}]}
        ],
        "generationConfig": {
            "temperature": 0.1,
            "responseMimeType": "application/json",
            "responseSchema": schema
        }
    }

    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST"
    )
    with urllib.request.urlopen(req, timeout=30) as response:
        result_tree = json.loads(response.read().decode("utf-8"))
        json_text = result_tree["candidates"][0]["content"]["parts"][0]["text"]
        # 因为开了 Structured Output，这里 100% 可以直接 parse 成 Python 字典！
        return json.loads(json_text)


def main():
    cleaned_rows = []
    print(f"🧹 开始清洗 {len(RAW_PARENT_COMMENTS)} 条杂乱家长评论...\n")

    for idx, comment in enumerate(RAW_PARENT_COMMENTS, start=1):
        print(f"正在处理第 {idx} 条评论...")
        record = extract_structured_review(comment)
        record["raw_comment"] = comment
        cleaned_rows.append(record)
        print("  -> 提取结果:", record)

        # 👇 TODO 2A（间隔复习第 6 课 429 限流防护！）：
        # 为了防止批量循环调 API 太快撞上 429 Too Many Requests，
        # 请在这里加一行代码，让程序每次循环后暂停休息 1 秒钟（提示：上面已 import time）
        time.sleep(1)


    # 导出为标准 CSV（COMP5310 实战避坑：用 utf-8-sig 防止 Excel/Numbers 打开中文乱码！）
    output_path = Path(__file__).resolve().parent.parent / "data" / "cleaned_parent_reviews.csv"
    fieldnames = ["child_grade", "core_pain_point", "sentiment", "willingness_to_pay", "raw_comment"]

    with output_path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(cleaned_rows)

    print(f"\n✅ 清洗完成！已生成标准数据表：{output_path}")

    # 👇 TODO 2B（简单数据统计，不依赖 AI，纯 Python 自己写！）：
    # 请写 3-4 行代码，遍历 cleaned_rows，统计出 c 的“高意向家长”有几位，并 print 打印出来！
    # 在下面写你的 for 循环和 if 判断：
    high_intent_count = 0

    for row in cleaned_rows:
        if row["willingness_to_pay"] >= 4:
            high_intent_count += 1

    print(f"🔥 高付费意向家长（>=4分）共：{high_intent_count} 位")


if __name__ == "__main__":
    main()
