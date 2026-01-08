# Agent Learning

> Day 01

## How to run
1. Create `.env` with `ANTHROPIC_API_KEY`
2. `pip install -r requirements.txt`
3. `python3 day01.py`

## Knowledge
1. Token是LLM分析文本的基本单位，一个token可能是4个英文字母，几个中文字等等。
2. Ttokenizer 基于大量语料，通过统计合并规则来构建 token 表。
3. 对于文本，先用encoder将文本拆成token_id，再扔给LLM进行预测，LLM也会输出一个token_id，由decoder将其翻译回汉字。
4. AI agent能够通过响应用户的需求，大模型能够在agent框架下决定是否调用AI tools

> Day 02

## Knowledge
1. System prompt是最高优先级，可以规定agent扮演的角色，并且限定输出格式。
2. temperature低的时候，回答固定而死板；temperature高的时候，回答更具有开放性（权重低的预测更有可能被采纳），可能更适合文学创作。