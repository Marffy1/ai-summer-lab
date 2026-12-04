# 模拟一段“粗心 AI”写出的学生成绩统计代码，里面藏了 3 个经典 Bug！
# 挑战：每运行一次，只看终端最底下的 Traceback，亲手修好一个 Bug，直到全部通关！

student_record = {
    "name": "Marffy",
    "scores": [90, 85, 95]
}

# Bug 1：试图取出第 3 次测验的成绩（95）
last_score = student_record["scores"][2]

# Bug 2：试图取出学生的专业（仔细看上面字典里有没有这个 Key？）

major = student_record.get("major", "CS-AI")
# Bug 3：试图把文字和整数直接用 + 号拼在一起
summary = student_record["name"] + " (" + major + ") 的最新成绩是: " + f"{last_score}"

print(summary)
print("🎉 恭喜！你已像专业工程师一样亲手消灭了全部 3 个经典 Bug！")
