import os
from typing import Optional

from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import PydanticOutputParser, JsonOutputParser
from pydantic import BaseModel, Field  # 修改点

load_dotenv(override=True)

# 大模型
model = ChatOpenAI(
    api_key=os.environ.get("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    model="qwen3.6-flash-2026-04-16",
    temperature=0.1,
    timeout=60,
)

class Joke(BaseModel):
    """给用户讲的一个笑话"""
    setup: str = Field(description="笑话的开头")
    punchline: str = Field(description="笑话的妙语")
    rating: Optional[int] = Field(default=None, description="1-10分评分")

# Pydantic 解析器
# parser = PydanticOutputParser(pydantic_object=Joke)
# print(parser.get_format_instructions())
# JSON 解析器 JSON Schema
parser = JsonOutputParser(pydantic_object=Joke) # 返回字典

template = "回复用户问题,\n返回结构说明：{format_instructions}\n用户问题:{query}\n"

prompt = PromptTemplate(
    template=template,
    partial_variables={"format_instructions": parser.get_format_instructions()},  # 部分变量提前绑定
    input_variables=["query"],   # 必须是列表
)
prompt.invoke({"query":"讲一个关于跳舞的笑话"})

chain = prompt | model | parser

print(chain.invoke({"query": "讲一个关于跳舞的笑话"}))
