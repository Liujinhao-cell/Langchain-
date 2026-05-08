import os

from dotenv import load_dotenv
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage, trim_messages, filter_messages, \
    merge_message_runs
from langchain_openai import ChatOpenAI

load_dotenv(override=True)

model = ChatOpenAI(
    api_key=os.environ.get("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    model="qwen3.6-flash-2026-04-16",
    tiktoken_model_name="gpt-3.5-turbo",
    temperature=0.1,  # 调低温度，更听话
    timeout=60,
)

# messages = [
#     SystemMessage(content="you're a good assistant"),
#     HumanMessage(content="hi! I'm bob"),
#     AIMessage(content="hi!"),
#     HumanMessage(content="I like vanilla ice cream"),
#     AIMessage(content="nice"),
#     HumanMessage(content="whats 2 + 2"),
#     AIMessage(content="4"),
#     HumanMessage(content="thanks"),
#     AIMessage(content="no problem!"),
#     HumanMessage(content="having fun?"),
#     AIMessage(content="yes!"),
#     HumanMessage(content="What's my name?"),
# ]
# messages = [
#     SystemMessage("你是⼀个聊天助⼿", id="1"),
#     HumanMessage("⽰例输⼊", id="2"),
#     AIMessage("⽰例输出", id="3"),
#     HumanMessage("真实输⼊", id="4"),
#     AIMessage("真实输出", id="5"),
# ]
messages = [
    SystemMessage("你是⼀个聊天助⼿。"),
    SystemMessage("你总是以笑话回应。"),
    HumanMessage("为什么要使⽤ LangChain?"),
    HumanMessage("为什么要使⽤ LangGraph?"),
    AIMessage("因为当你试图让你的代码更有条理时，LangGraph 会让你感到“节点”是个好主意！"),
    AIMessage("不过别担⼼，它不会“分散”你的注意⼒！"),
    HumanMessage("选择LangChain还是LangGraph?"),
]
# 使⽤ trim_messages 减少发送给模型的消息数量
trimmer = trim_messages(
    max_tokens=11,  # 修剪消息的最⼤令牌数，根据你想要的谈话⻓度来调整
    strategy="last",  # 修剪策略：
    # “last”（默认）：保留最后的消息。
    # “first”：保留最早的消息。
    token_counter=len,  # 传⼊⼀个函数或⼀个语⾔模型（因为语⾔模型有消息令牌计数⽅法）
    include_system=True,  # 如果想始终保留初始系统消息，可以指定
    allow_partial=False,  # 是否允许拆分消息的内容
    start_on="human",  # 如果需要确保我们的第⼀条消息（不包括系统消息）始终是特定类型，可以指定 start_on
)
#
# print(filter_messages(include_types="human").invoke(messages))
filter_messages(messages, exclude_ids=["3"], include_types=[HumanMessage, AIMessage])

merge = merge_message_runs(messages)

# chain = merge | model
# chain.invoke(messages).pretty_print()

model.invoke(merge).pretty_print()
# chain = trimmer | model
# print(trimmer.invoke(messages))
# print(chain.invoke(messages))
