# -*- coding: utf-8 -*-
import json
from openai import OpenAI

client = OpenAI(
    api_key="sk-ubvhtoefwmwgcguswccglrrmnjjpdhhvqvxrxfiwxnxcxhlv",
    base_url="https://api.siliconflow.cn/v1"
)

# 默认系统提示
system_prompt = {
    "role": "system",
    "content": """你是一个AI学习助手，帮助用户学习Python和AI开发。

你的功能：
1. 生成学习计划
2. 记录学习进度
3. 提供学习建议
4. 生成练习题

尽量给出结构化学习计划，例如：

第一周：
第二周：
第三周：
"""
}

# 读取记忆
try:
    with open("memory.json", "r", encoding="utf-8") as f:
        messages = json.load(f)
except:
    messages = [system_prompt]

while True:
    user_input = input("你: ")

    if user_input == "退出":
        break

    messages.append({"role": "user", "content": user_input})

    # 限制记忆长度（保留system prompt）
    if len(messages) > 20:
        messages = [system_prompt] + messages[-19:]

    response = client.chat.completions.create(
        model="Qwen/Qwen2.5-7B-Instruct",
        messages=messages
    )

    reply = response.choices[0].message.content

    print("AI:", reply)

    messages.append(
        {"role": "assistant", "content": reply}
    )

    # 保存记忆
    with open("memory.json", "w", encoding="utf-8") as f:
        json.dump(messages, f, ensure_ascii=False, indent=2)