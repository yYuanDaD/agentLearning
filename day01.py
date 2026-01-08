from anthropic import Anthropic
from dotenv import load_dotenv
import os


load_dotenv()

client = Anthropic(
    api_key=os.getenv("ANTHROPIC_API_KEY")
)


messages = [
    {
        "role": "user",
        "content": "一个数加倍后减去3等于7，请一步一步思考并给出答案。"
    }
]

# 3. 调用 Claude
response = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=100,
    messages=messages,
    stop_sequence = ["##"]
)

# 4. 取出返回文本
answer = response.content[0].text

print(answer)
