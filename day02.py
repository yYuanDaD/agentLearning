from anthropic import Anthropic
import os
from dotenv import load_dotenv

load_dotenv()
client = Anthropic(
    api_key=os.getenv("ANTHROPIC_API_KEY")
)

system_prompt0 = """
你是一个耐心的学习助教，我会向你提问一个概念。
你的回答必须严格包含：
1. 三点解释
2. 一个例子
3. 一个方便理解的练习题
请用JSON的格式输出，例如：
{
    "explanation": [],
    "example": "",
    "exercise": ""
}
"""

response = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=512,
    system=system_prompt0,
    messages=[
        {"role": "user", "content": "魔法是什么"}
    ]
)

print(response.content[0].text)
