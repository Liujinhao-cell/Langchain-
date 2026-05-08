from langchain_core.messages import HumanMessage, SystemMessage
from langchain_ollama import ChatOllama

ollama_model = ChatOllama(model="deepseek-r1:8b",base_url="http://localhost:11434")
messages = [
    SystemMessage(content="补全一个故事"),
    HumanMessage(content="一只猫正在....")
]
print(ollama_model.invoke(messages).content)