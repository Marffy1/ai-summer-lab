import csv
import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path

from pypdf import PdfReader

MODEL_NAME = "gemini-3.5-flash-lite"
MAX_PAGES_TO_PROCESS = 9   # 每次先处理前 9 页，控制耗时和免费额度
PAGES_PER_CHUNK = 3        # 每 3 页合并成 1 个批次送给 AI，减少 API 请求次数


def load_api_key():
    """向上查找仓库根目录的 .env 保险箱（也兼容未来独立部署）"""
    project_dir = Path(__file__).resolve().parent
    repo_root = Path(__file__).resolve().parents[2]
    for candidate in (project_dir / ".env", repo_root / ".env"):
        if candidate.exists():
            for line in candidate.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    key, value = line.split("=", 1)
                    if key.strip() == "GEMINI_API_KEY":
                        return value.strip().strip('"').strip("'")
    return os.environ.get("GEMINI_API_KEY")


def extract_pdf_chunks(pdf_path, max_pages=MAX_PAGES_TO_PROCESS, pages_per_chunk=PAGES_PER_CHUNK):
    """【E - Extract 抽取车间】：从 PDF 课件剥离文字，并按每 3 页切成小块"""
    reader = PdfReader(pdf_path)
    total_pages = len(reader.pages)
    limit = min(total_pages, max_pages)
    print(f"📄 正在读取课件：{pdf_path.name}（共 {total_pages} 页，本次抽取前 {limit} 页）")

    page_texts = []
    # 👇 TODO 1（专项验收：何时用 range() + 点语法！）：
    # 我们需要按页码编号 i（从 0 到 limit-1）逐页抽出文字，并标上第几页。
    # 请写一个 for i in range(limit): 循环，在循环体里完成 2 行代码：
    #   1. text = reader.pages[i].extract_text() or ""
    #   2. page_texts.append(f"--- Page {i + 1} ---\n{text.strip()}")
    for i in range(limit):
        text = reader.pages[i].extract_text() or ""
        page_texts.append(f"--- Page {i + 1} ---\n{text.strip()}")


    chunks = []
    for start in range(0, len(page_texts), pages_per_chunk):
        batch_text = "\n\n".join(page_texts[start:start + pages_per_chunk])
        if batch_text.strip():
            chunks.append({
                "page_range": f"P{start + 1}-P{min(start + pages_per_chunk, limit)}",
                "content": batch_text
            })
    return chunks


def transform_chunk_with_ai(chunk_text, source_name, page_range):
    """【T - Transform 转换车间】：用 Structured Output 铁皮答题卡洗出结构化考点"""
    api_key = load_api_key()
    if not api_key:
        raise ValueError("未找到 GEMINI_API_KEY，请确认仓库根目录存在 .env 文件！")

    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL_NAME}:generateContent"
    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": api_key,
    }

    schema = {
        "type": "OBJECT",
        "properties": {
            "concepts": {
                "type": "ARRAY",
                "description": "从这段课件中提炼出的 2 到 4 个最核心考试知识点",
                "items": {
                    "type": "OBJECT",
                    "properties": {
                        "topic_category": {
                            "type": "STRING",
                            "description": "所属大模块分类（用2-6个中文字概括，如：基础概念、核心算法、网络协议、数据清洗）"
                        },
                        "term_en": {
                            "type": "STRING",
                            "description": "核心英文专业术语"
                        },
                        "term_cn": {
                            "type": "STRING",
                            "description": "对应中文专业术语"
                        },
                        "difficulty": {
                            "type": "INTEGER",
                            "description": "考试掌握难度，1到5之间的整数（5为最难最易考）"
                        },
                        "exam_summary": {
                            "type": "STRING",
                            "description": "用通俗中文在50字以内讲透该考点的核心原理"
                        },
                        "quiz_question": {
                            "type": "STRING",
                            "description": "围绕该考点出 1 道简短的自测思考题（不附答案）"
                        }
                    },
                    "required": [
                        "topic_category",
                        "term_en",
                        "term_cn",
                        "difficulty",
                        "exam_summary",
                        "quiz_question"
                    ]
                }
            }
        },
        "required": ["concepts"]
    }

    payload = {
        "systemInstruction": {
            "parts": [{
                "text": (
                    "你是一位顶尖大学 CS 课程助教。请阅读大学课件片段，过滤掉目录、版权页和废话，"
                    "精准提炼出真正会考的核心知识点、中英术语与自测题。如果该片段完全是封面/目录无实质知识点，返回空列表。"
                )
            }]
        },
        "contents": [{
            "parts": [{"text": f"课件名称：{source_name}（页码 {page_range}）\n\n以下是课件原文：\n{chunk_text[:8000]}"}]
        }],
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
    try:
        with urllib.request.urlopen(req, timeout=100) as response:
            result_tree = json.loads(response.read().decode("utf-8"))
            json_text = result_tree["candidates"][0]["content"]["parts"][0]["text"]
            parsed = json.loads(json_text)
            return parsed.get("concepts", [])
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", errors="replace")
        print(f"\n❌ API 报错 {e.code} {e.reason}:\n{detail}")
        raise


def load_outputs(records, output_dir):
    """【L - Load 加载落盘车间】：同时生成给 Pandas 吃的 CSV 和给自己背书的 Markdown 笔记！"""
    csv_path = output_dir / "extracted_concepts.csv"
    md_path = output_dir / "study_sheet.md"

    fieldnames = [
        "source_pdf",
        "page_range",
        "topic_category",
        "term_en",
        "term_cn",
        "difficulty",
        "exam_summary",
        "quiz_question",
    ]
    with csv_path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)

    lines = ["# 📚 自动生成的双语考点与自测复习单\n"]
    for idx, item in enumerate(records, start=1):
        stars = "⭐" * int(item["difficulty"])
        lines.append(f"## {idx}. {item['term_en']}（{item['term_cn']}）")
        lines.append(f"- **分类**：{item['topic_category']} | **来源**：{item['source_pdf']} ({item['page_range']}) | **难度**：{stars}")
        lines.append(f"- **核心精讲**：{item['exam_summary']}")
        lines.append(f"- **自测思考**：{item['quiz_question']}\n")

    md_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"\n💾 数据已落盘：")
    print(f"   1. 结构化数据表（给 Pandas EDA 用）: {csv_path}")
    print(f"   2. 双语复习笔记（给自己考前背书用）: {md_path}")


def main():
    project_dir = Path(__file__).resolve().parent
    input_dir = project_dir / "input_pdfs"
    output_dir = project_dir / "output"
    output_dir.mkdir(exist_ok=True)

    pdf_files = sorted(input_dir.glob("*.pdf"))
    if not pdf_files:
        print(f"⚠️ 未在 {input_dir} 中找到任何 .pdf 文件！请先拖入 1 份课件 PDF。")
        return

    all_records = []
    for pdf_path in pdf_files:
        chunks = extract_pdf_chunks(pdf_path)
        for chunk in chunks:
            print(f"   🤖 正在用 Gemini 清洗 {chunk['page_range']} 的考点...")
            concepts = transform_chunk_with_ai(chunk["content"], pdf_path.name, chunk["page_range"])

            # 👇 TODO 2（综合实战：不带 range 的循环 + 补充来源字段 + 429 防护！）：
            # 请写一个 for concept in concepts: 循环，做 3 件事：
            #   1. concept["source_pdf"] = pdf_path.name
            #   2. concept["page_range"] = chunk["page_range"]
            #   3. all_records.append(concept)
            # 然后在 for concept 循环结束后（与它同缩进），加一行 time.sleep(1) 预防 HTTP 429 限流！
            for concept in concepts:
                concept["source_pdf"] = pdf_path.name
                concept["page_range"] = chunk["page_range"]
                all_records.append(concept)
            time.sleep(3)

                




    if not all_records:
        print("⚠️ 没有提取出有效知识点，请换一份含文字内容的 PDF 课件重试。")
        return

    load_outputs(all_records, output_dir)
    print(f"\n🎉 ETL 流水线大获全胜！共清洗入库 {len(all_records)} 条结构化核心考点！")


if __name__ == "__main__":
    main()
