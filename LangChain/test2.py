import os

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, SystemMessage

load_dotenv(override=True)
# Langchain封装
deepseek_model = init_chat_model("deepseek-chat",model_provider="deepseek")
# print(f"deepseek model: {deepseek_model.invoke("你是谁？").content}")
config_model = init_chat_model(model="deepseek-chat",
                               model_provider="deepseek",
                               temperature=0.3,
                               max_tokens=1024,
                               configurable_fields=("max_tokens","model","temperature",),
                               config_prefix="first",
                               )
messages = [
    SystemMessage(content="补全一个故事"),
    HumanMessage(content="一只猫正在....")
]

print(f"deepseek model: {deepseek_model.invoke(input=messages, 
                                               config={"configurable": {
                                                   "model": "deepseek-chat",
                                                   "temperature": 0.3,
                                                   "first_max_tokens": 10
                                               }}
                                               )}")
