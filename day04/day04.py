from anthropic import Anthropic
from dotenv import load_dotenv
import os
import json


load_dotenv()

client = Anthropic(
    api_key=os.getenv("ANTHROPIC_API_KEY")
)

model = "claude-sonnet-4-20250514"

def calculator(expression: str) -> str:
    try:
        return str(eval(expression))
    except Exception as e:
        return f"error: {e}"

class Agent:
    def __init__(self):
        self.history = []
        
    def llm_decide(self, question):
        tool_result = []
        response = client.messages.create(
            model=model,
            max_tokens=500,
            temperature=0.1,
            system="""
你能使用一个名为calculator的工具来计算一个表达式。
def calculator(expression: str) -> str:
    try:
        return str(eval(expression))
    except Exception as e:
        return f"error: {e}"
        
用户向你发送了一个问题，找出当中需要用到calculator的地方，将所有这些内容按顺序输出。
输出格式：仅输出一个JSON，不要有任何多余的解释文字。每个field必须填写
样例：
[
    {
        "tool": "calculator",
        "input": "4 * 7",
        "explanation": "四周有多少天"
    }
]
            """,
            messages=self.history + [{"role": "assistant", "content": "```json"}],
            stop_sequences=["```"]
        )
        tool_input = json.loads(response.content[0].text)
        
        for item in tool_input:
            tool_result.append({"tool": "calculator", "input": item["input"], "output": calculator(item["input"]), "explanation": item["explanation"]})
            
        return tool_result

    def llm_explain(self, question, tool_result=None):
        system_prompt = f"""
用户向你提出了一个问题:
<question>
{question}
</question>

同时你通过名为calculator的工具得到了一些帮助:
<tool_result>
{json.dumps(tool_result, ensure_ascii=False, indent=2)}
</tool_result>

tool_result是一个JSON，格式如下：
[
    {
        "tool": "calculator",
        "input": string,  比如说"1+1"
        "output": string,  比如说"2" 或者是error
        "explanation": string, 比如说四周有多少天，是对计算内容的解释。
    }
]
现在请你回答用户的问题，并且明确指出哪些地方利用到了calculator的结果。
        """
        self.add_ass_message(f"Tool result: \n{json.dumps(tool_result, ensure_ascii=False, indent=2)}")
        response = self.chat(system_prompt=system_prompt)
        return response
    
    def add_usr_message(self, content):
        self.history.append({"role": "user", "content": content})
        
    def add_ass_message(self, content):
        self.history.append({"role": "assistant", "content": content})
    
    def chat(self, temperature=0.2, stop_sequences=None, system_prompt=None):
        if stop_sequences is None:
            stop_sequences = []
            
        params = {
            "model": model,
            "max_tokens": 500,
            "temperature": temperature,
            "stop_sequences": stop_sequences,
            "messages": self.history
        }
        
        if system_prompt:
            params["system"] = system_prompt
            
        response = client.messages.create(**params)
        return response.content[0].text
        
    def run(self, question):
        self.add_usr_message(question)
        tool_result = self.llm_decide(question)
        if tool_result:
            response = self.llm_explain(question, tool_result)
        else:
            response = self.chat()
        self.add_ass_message(response)
        print(response)

def generate_dataset(num):
    prompt = f"""
生成{num}个简单的问题，每个问题中应当包含0-3个简单的数学算式，放在一个json中
举例：小红每秒走1+1米，家离学校100米，她要走多久才能到学校？
json格式：
[
    {{
      "question": "小红每秒走1+1米，家离学校100米，她要走多久才能到学校？"
    }}
]
除了json之外不要输出任何多余内容。
    """
    response = client.messages.create(
        model=model,
        max_tokens=500,
        messages=[{"role": "user", "content": prompt}, {"role": "assistant", "content": "```json"}],
        stop_sequences=["```"]
    )
    ans = response.content[0].text
    return json.loads(ans)


