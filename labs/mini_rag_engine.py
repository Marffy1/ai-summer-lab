import json
import time
import urllib.error
import urllib.request

from cosine_math_lab import cosine_similarity
from first_api_call import ask_gemini, load_api_key

EMBEDDING_MODEL = "gemini-embedding-001"

# 你的迷你私有知识库（包含普通科普 + Google 绝对不知道的私有课程信息！）
KNOWLEDGE_BASE = [
    "线粒体（Mitochondria）是动植物细胞共有的细胞器，负责通过有氧呼吸把营养物质转化为 ATP 能量，被称为细胞的动力引擎。",
    "叶绿体（Chloroplast）只存在于植物细胞中，能吸收太阳光进行光合作用，把二氧化碳和水变成有机物和氧气。",
    "氯化钠（NaCl）是食盐的主要成分，由钠离子和氯离子通过离子键结合而成，溶于水后能导电。",
    "Marffy 老师 2026 年青少年 AI 创造营的官方吉祥物是一只戴着显微镜的澳洲考拉，名字叫「米可（Miko）」。",
    "Marffy 老师青少年 AI 创造营采用项目制学习（PBL），第 3 节体验课结尾每位学员都会把自己的科普网页上线到 GitHub Pages 拿到专属二维码。"
]


def get_embedding(text):
    """调用 Google 真实向量嵌入 API，把一句话翻译成高维数字坐标列表"""
    api_key = load_api_key()
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{EMBEDDING_MODEL}:embedContent"
    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": api_key,
    }
    payload = {
        "content": {
            "parts": [{"text": text}]
        }
    }

    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST"
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            result = json.loads(response.read().decode("utf-8"))
            return result["embedding"]["values"]
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", errors="replace")
        print(f"\n❌ Embedding API 报错 {e.code} {e.reason}:\n{detail}")
        raise


def build_vector_store(documents):
    """第 1 步（Indexing）：把所有知识卡片转换成向量存起来"""
    vector_store = []
    print(f"📚 正在调用 {EMBEDDING_MODEL} 为 {len(documents)} 条知识建立向量坐标库...")

    # 👇 TODO 3（综合验收：无 range 循环 + 间隔复习 429 防护！）：
    # 请写一个【不需要 range()】的 for 循环，遍历 documents 里的每一条文字 doc：
    #   1. 调用 vec = get_embedding(doc) 拿到向量
    #   2. 把 {"text": doc, "vector": vec} 追加进 vector_store（提示：vector_store.append(...)）
    #   3. 调用 time.sleep(0.5) 休眠 0.5 秒，防止触发 HTTP 429 限流！
    for doc in documents:
        vec = get_embedding(doc)
        vector_store.append({"text": doc, "vector": vec})
        time.sleep(0.5)



    if vector_store:
        dims = len(vector_store[0]["vector"])
        print(f"✅ 建库完成！每句话都被翻译成了 {dims} 维的高维空间坐标！\n")
    return vector_store


def retrieve_top_k(query, vector_store, k=2):
    """第 2 步（Retrieval）：把问题也转成向量，用你手写的余弦相似度 O(n) 扫出最像的 k 条小抄"""
    query_vec = get_embedding(query)
    scored_docs = []

    for item in vector_store:
        score = cosine_similarity(query_vec, item["vector"])
        scored_docs.append((score, item["text"]))

    # 按相似度从高到低排序（reverse=True 代表降序）
    scored_docs.sort(key=lambda pair: pair[0], reverse=True)
    return scored_docs[:k]


def rag_answer(user_question, vector_store):
    """第 3 步（Augmented Generation）：把抽出来的小抄塞给大模型作答"""
    print("=" * 55)
    print(f"❓ 用户提问：{user_question}")

    top_chunks = retrieve_top_k(user_question, vector_store, k=2)
    print("🔎 语义检索抽出的 Top-2 小抄：")
    context_lines = []
    for score, text in top_chunks:
        print(f"   [相似度 {score:.4f}] {text}")
        context_lines.append(f"- {text}")

    context_block = "\n".join(context_lines)
    system_prompt = (
        "你是严谨的 RAG 知识库助教。"
        "你必须【严格且仅仅】根据下方提供的【参考小抄】回答用户问题。"
        "如果小抄里找不到答案，请直接回答“抱歉，当前知识库中没有收录这方面的信息”，绝对禁止编造！"
    )
    augmented_prompt = f"【参考小抄】：\n{context_block}\n\n【用户问题】：{user_question}"

    _, answer, _ = ask_gemini(augmented_prompt, system_prompt, temperature=0.1)
    print(f"\n🤖 RAG 零幻觉回答：\n{answer}\n")


if __name__ == "__main__":
    store = build_vector_store(KNOWLEDGE_BASE)

    # 测试 1：语义搜索魔力（提问里完全没出现“线粒体”三个字，看它能不能精准揪出来！）
    rag_answer("细胞里面的能量发电厂叫什么名字？", store)
    time.sleep(1)

    # 测试 2：私有知识魔力（Google 训练时绝不可能知道你的吉祥物，看它能不能答对！）
    rag_answer("Marffy 老师的 AI 创造营吉祥物是什么动物，叫什么名字？", store)
    time.sleep(1)

    # 测试 3：防幻觉红线测试（故意问一个知识库里根本没有的问题，看它老不老实！）
    rag_answer("Marffy 老师的 AI 创造营学费是多少澳币？", store)
