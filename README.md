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
4. 对于tools的streaming功能，需要关注top key-value pairs:比如说{"A": xx, "B": {"a": xx, "b": xx}}这里A和B都是top,在streaming的时候api会进行JSON validation，也就是等待一个top key-value pair完整出现后才会发送回服务器，但这会造成一些不想看到的延迟（比如说server的某个工具只关注B的a，但是b很长，那么在b输出完成之前都不能获取到a的信息），因此可以开启**fine_grained**跳过JSON validation，让api每次捕获到若干组输出就立刻stream出来。但要注意的是，fine_grained下JSON很可能无效，因此要做好判断


> Day 07

## Knowledge
1. 不同的claude模型有不同的文本编辑函数构架（schema），开发者需要根据这些schema自行创造相应的文本编辑工具，比如说打开文件、修改文件内容等
2. web search功能也是类似，并且可以指定在某些特定的域名下进行搜索。

> Day 08

## Knowledge
1. 可以在api中开启thinking模式，但也有可能会收到redacted_thinking，也就是将thinking的内容加密。这可能是为了安全考虑，或者是prompt内容不太对
2. ImageBlock可以传本地图片（base64），也可以通过url访问在线图片
3. 数个数要有好prompt：可以让llm用不同方法数（最后数出来一样），也可以给一个样例图片并且附上答案 
4. 也可以将pdf用base64编码，变为document发给claude
5. 可以加入citation，让claude的输出加入信息来源


> Day 09

## Knowledge
1. prompt cache能够减少llm处理上下文的开销（对于上一条message，处理后结果放进cache中，无须再次处理）
2. 在一条request中，claude先处理tools，然后system prompt，接着是user/assistant message。在断点之前的消息将会被放入cache中，对于多个不同的断点，选择相同的前缀。（必须任何地方都一模一样！） 
3. file api：允许用户提前上传文档，并获取一个文档ID，在后续请求中引用该文档。
4. code execution是在一个无网络、隔离的docker中执行python代码。可能生成一个file id，可以用它来下载文件。 

> Day10

## Knowledge
1. MCP server中有一些现成的tool schema和function，这些tools是由MCP而不是自己的服务器运行的。可以通过MCP client访问MCP server 
2. @mcp.tool/prompt/resource: 装饰器定义MCP服务器。tool是工具，resource是静态或动态资源（动态资源可以将uri中的部分作为函数参数），prompt是预设，在这个cli项目中可以用/调用，其实就是方便调用一个现成的prompt。参数要用Field来让AI理解如何调用工具，详细看例子。
3. 可以有一个client来实际上与MCP server通信。mcp_server.py实际上就是在搭建服务器（内部资源：docs，注册的函数:fetch_doc等），与client用stdio进行通信
4. MCP Client = 启动 Server + 封装通信协议，用简单的 Python 方法调用，就能和 MCP Server 交互，

> Day11

## Knowledge
1. RAG（Retrieval Augmented Generation）: 把file分为多个chunk喂给模型，这样对于复杂的文本，模型可以快速找到有相关消息的chunk，节约上下文开销。
2. RAG划分文本的策略有很多，需要一个预处理chunk的步骤，也需要一些搜索机制来找到相对应的chunk，并且找出来的chunk可能没有所有模型需要的信息，甚至是让模型错误估计它的信息。
3. 一些可能的chunk策略：
   + 基于size，尝试均等划分一篇文章；每个chunk可以overlap一些额外的上下文来保证相关性
   + 基于structure，如果文章是用markdown写的，那么通过##等可以很快分chunk
   + 基于semantic，通过nlp，直接划分为有相关性的句子组。
4. 可以通过voyage来生成embedding。这些embedding意味着chunk有什么信息。再将这些embedding组成向量数据库，通过寻找用户查询文本对应的embedding最近的distance得出结果chunk。结果chunk一般可以附上参考资料等帮助llm进行理解以便于生成答案。
5. BM25工作流程：先将用户查询tokenize，然后在文档中搜索每个token的出现次数，然后将出现频率高的赋予低一点的importance。最后找到importance最高的chunk。这是一种替换vector database的方法

> Day12

## Knowledge
1. VectorDatabase和BM25函数有相似的接口，因此可以考虑用一个retriever来将二者的查询结果混在一起——Reciprocal Rank Fusion。简单来说就是将二者的rank混在一起进行计算算出一个score，再计算出一个final score
2. rerank是指将输出的最相关chunk结果再喂给llm，通过适当的prompt，让llm再次辅助依据相关性排序。
3. Contextual Retrieval: chunk源文档之后，让claude在每段chunk之间加入上下文来使得chunk更可读。如果源文档过大不能放进一个prompt中，可以对于靠后的chunk只提供部分靠前的chunk来作为生成contextual的线索


> Day13

## Knowlegde
1. 可以让claude code阅读项目的README并做好初始化，同时通过`/init ...`来创造claude.md来帮助claude理解，相当于创建上下文
2. 可以通过#向claude添加memory（比如维持某种特定的变量命名方式），当前项目一直生效
3. 让claude帮忙git commit
4. 这一条是由 Claude (Opus 4.5) 自动添加的，用于演示 AI 辅助编辑和提交功能
5. 两种workflow: 
    + 告诉需求，让claude计划一个solution（不写代码），再让claude进行implement
    + 告诉需求，让claude创造一些新需求的测试样例（不写代码），再让claude来实现这些测试（挑选和需求相关的测试），让claude写代码直到来通过测试
6. 可以类似git worktree的机制，用不同的claude code进行并行开发，将不同的更改merge之后commit