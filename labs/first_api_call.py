import json
import os
import urllib.error
import urllib.request
from pathlib import Path


def load_api_key():
    """安全地从根目录的 .env 保险箱中读取密钥，代码里绝不写死密码"""
    env_path = Path(__file__).resolve().parent.parent / ".env"
    if env_path.exists():
        for line in env_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, value = line.split("=", 1)
                if key.strip() == "GEMINI_API_KEY":
                    return value.strip().strip('"').strip("'")
    return os.environ.get("GEMINI_API_KEY")


def ask_gemini(user_question, system_prompt, temperature=0.3):
    api_key = load_api_key()
    if not api_key or "把你的真实密钥" in api_key:
        raise ValueError("未找到有效的 GEMINI_API_KEY，请检查根目录的 .env 文件！")

    # 1. 收件地址（Endpoint）：调用免费层主力模型 gemini-3.8-flash
    model = "gemini-3.5-flash-lite"
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"

    # 2. 快递单与门禁卡（HTTP Headers）：密钥放 Header 比放 URL 更安全！
    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": api_key,
    }

    # 3. 包裹正文（HTTP Body）：组装系统人设、用户提问与温度参数
    payload = {
        "systemInstruction": {
            "parts": [{"text": system_prompt}]
        },
        "contents": [
            {
                "parts": [{"text": user_question}]
            }
        ],
        "generationConfig": {
            "temperature": temperature
        }
    }

    # 将 Python 字典序列化为 JSON 字节流，打包成 POST 请求
    data_bytes = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data_bytes, headers=headers, method="POST")

    try:
        # 正式通过 HTTPS 发送 POST 请求并等待服务器回包
        with urllib.request.urlopen(req, timeout=30) as response:
            status_code = response.status
            raw_body = response.read().decode("utf-8")
            result_tree = json.loads(raw_body)

            # 复习第 3 课！顺着 JSON 树剥洋葱抠出 AI 的回答和 Token 消耗
            reply_text = result_tree["candidates"][0]["content"]["parts"][0]["text"]
            usage = result_tree.get("usageMetadata", {})

            return status_code, reply_text, usage

    except urllib.error.HTTPError as e:
        error_detail = e.read().decode("utf-8", errors="replace")
        print(f"\n❌ 撞上了 HTTP 错误印章: {e.code} {e.reason}")
        print(f"服务器返回的详细原因:\n{error_detail}")
        raise


if __name__ == "__main__":
    my_system_prompt = (
        "你是一位专门教中国初中生的苏格拉底式生物老师。"
        "不管学生问什么，绝对不要直接背诵枯燥定义，而是先用 1 个超级生动的生活比喻启发他，"
        "并在最后反问他 1 个引导思考的小问题。总字数控制在 120 字以内。"
    )
    my_question = "老师，植物细胞为什么一定要有细胞壁，而动物细胞没有呢？"

    print("🚀 正在向 Google 大模型服务器发送 HTTPS POST 请求...")
    code, answer, tokens = ask_gemini(my_question, my_system_prompt, temperature=0.5)

    print(f"\n✅ HTTP 快递回执状态码: {code} OK")
    print("=" * 45)
    print(answer)
    print("=" * 45)
    print(
        f"📊 本次 Token 账单 -> "
        f"输入(Input): {tokens.get('promptTokenCount')} | "
        f"输出(Output): {tokens.get('candidatesTokenCount')} | "
        f"总计(Total): {tokens.get('totalTokenCount')}"
    )
