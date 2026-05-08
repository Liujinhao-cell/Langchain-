import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langsmith import Client

load_dotenv(override=True)
# 1. 模型配置
model = ChatOpenAI(
    model="deepseek-chat",
    api_key=os.environ.get("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com/v1",
    temperature=0.1
)
client = Client()
prompt = client.pull_prompt("hardkothari/prompt-maker", include_model=True)
chain = prompt | model
while True:
    task = input("\n你的任务是什么？{输入quit退出聊天}\n")
    if task == "quit":
        break
    lazy_prompt = input("\n你的当前任务的提示词是什么？{输入quit退出聊天}\n")
    if lazy_prompt == "quit":
        break
    chain.invoke({
    "task": task,
    "lazy_prompt": lazy_prompt,
    }).pretty_print()
