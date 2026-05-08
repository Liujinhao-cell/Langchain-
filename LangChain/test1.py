from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage,SystemMessage
from dotenv import load_dotenv  # 加载环境变量
import os
from langchain.chat_models import init_chat_model

load_dotenv(override=True)

# 初始化 LLM (三方集成包)
llm = ChatOpenAI(
    api_key=os.environ.get("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    model="qwen3.6-flash-2026-04-16",
    temperature=0.7,
    max_tokens=None,
    timeout=30,
    max_retries=3,
)

# 测试
messages = [
    SystemMessage(content="补全一个故事"),
    HumanMessage(content="一只猫正在....")
]

parser = StrOutputParser()

# chain = llm | parser

# chain = RunnableSequence(first=llm, last=parser)

chain = llm.pipe(parser)

print(chain.invoke(messages))