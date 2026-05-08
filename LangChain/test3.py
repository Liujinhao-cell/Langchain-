import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from typing import Optional
from pydantic import BaseModel, Field
from langchain_core.messages import HumanMessage, SystemMessage

load_dotenv(override=True)

# 大模型
model = ChatOpenAI(
    api_key=os.environ.get("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    model="qwen3.6-flash-2026-04-16",
    temperature=0.1,  # 调低温度，更听话
    timeout=60,
)

# Pydantic 模型（缩进正确）
class Person(BaseModel):
    """一个人的信息"""
    name: Optional[str] = Field(default=None, description="这个人的名字")
    hair_color: Optional[str] = Field(default=None, description="头发颜色")
    skin_color: Optional[str] = Field(default=None, description="肤色")
    height_in_meters: Optional[str] = Field(default=None, description="以米为单位的身高")

# ✅ 关键修复：国内模型必须用 json_mode
structured_model = model.with_structured_output(schema=Person, method="json_mode")

# ✅ 超级强提示词（通义千问必须这样才会提取）
messages = [
    SystemMessage(content="""
    你是专业信息提取助手。
    严格按照给定的JSON格式输出，**只输出JSON，不要任何多余文字**。
    能提取到就填内容，提取不到填null。
    """),
    HumanMessage(content="请提取信息：史密斯身高6英尺，金发。")
]

# 调用
result = structured_model.invoke(messages)
print("✅ 提取结果：", result)