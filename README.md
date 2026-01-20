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

> Day 03

## Knowledge
1. streaming能够使得agent一边接受信息，一边执行决策。streaming类似于将回答一个token一个token吐出来的感觉。
2. 当llm的输出包含stop sequence时，立刻停止输出。
3. 可以利用assistant message和stop sequence使llm的输出格式化。比如说加入` ```json `的assistance message与` ``` `的stop sequence，可以使得llm输出json格式且没有多余内容。当然，也必须有一个比较好的system prompt.
4. ai利用工具的逻辑：先对问题进行处理，判断有没有什么地方需要用到工具；接着调用工具，再将结果再发送回llm

> Day 04

## Knowledge
1. prompt评估：先利用ai生成一些样本，用于测试prompt的表现。最终会生成一个分数，目标是找到尽可能好的prompt使分数高。
2. 通过观察prompt生成的结果，可以从多个方面进行评估：比如输出是否严格遵循格式（只输出json），输出的代码是否能跑；输出的内容是否正确，可解释性如何。前面部分的估分可以自己写代码评定（直接看代码是否可编译等等），而后面部分则需要模型进行估分。
3. 要严格处理tool输出的内容是否遵循结构。需要加入异常处理机制。
4. tool的调用是需要ai进行决策的，而非强制调用。
5. 工具的结果等内容是否需要加入assistant message，需要进一步思考。
6. 生成数据记得使用haiku，省钱

> Day 05

## Knowledge
1. 要注意判断“需不需要使用工具”
2. 需要用一个JSON schema来描述tool function https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview
3. 流程：用户发问题以及tool schema->model发送ToolUseBlock向服务器请求使用工具->服务器发送包含ToolResult的user消息块->model向用户发送包含回答的textBlock

> Day 06

## Knowledge
1. assistant message中可能有多个ToolUseBlock
2. Batch Tool可以使得agent同时发送多个并行的ToolUseBlock(其实就是将多个block合并成一个大block然后依次执行其中的tool)
3. 可以通过tool_chocie指定agent使用什么工具
