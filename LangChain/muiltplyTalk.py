import os

from dotenv import load_dotenv
from langchain_core.chat_history import InMemoryChatMessageHistory, BaseChatMessageHistory
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.runnables import RunnableWithMessageHistory
from langchain_openai import ChatOpenAI

load_dotenv(override=True)

model = ChatOpenAI(
    api_key=os.environ.get("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    model="qwen3.6-flash-2026-04-16",
    temperature=0.7,
    max_tokens=None,
    timeout=30,
    max_retries=3,
)

message = [
    HumanMessage(content="我是小明"),
]
message2 = [
    HumanMessage(content="我是谁")
    ]
# message2 = [
#     HumanMessage(content="我是小明"),
#     AIMessage(content="你好，小明！很高兴认识你。今天有什么我可以帮你的吗？无论是学习、工作、生活问题，还是随便聊聊，都可以随时告诉我哦～ 😊"),
#     HumanMessage(content="我是谁")
# ]
#
# model.invoke(message2).pretty_print()

#session_id
store = {}
# 根据会话id来查询会话里的消息列表
def get_session_history(session_id : str) -> BaseChatMessageHistory:
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

config = {
    "configurable":{"session_id":"1"}
}
with_history_model = RunnableWithMessageHistory(model,get_session_history)
with_history_model.invoke(message,config=config,).pretty_print()
with_history_model.invoke(message2,config=config,).pretty_print()