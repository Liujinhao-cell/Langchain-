import os
from typing import List, TypedDict, Annotated, Optional, Union
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field

load_dotenv(override=True)

model = ChatOpenAI(
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    model="qwen3.6-flash-2026-04-16",
    api_key=os.environ.get("DASHSCOPE_API_KEY"),
    temperature=0.1,
)

# ====================== 关键：提示词必须要求返回【数组】 ======================
message = [
    HumanMessage(
        content="""
请生成3个笑话。
必须严格返回JSON数组，格式如下：
{
    "jokes": [
        {
            "setup": "笑话开头",
            "punchline": "笑点",
            "rating": 9
        }
    ]
}
不要多余内容，不要解释。
"""
    )
]

class Joke(BaseModel):
    setup: str = Field(description="笑话的开头")
    punchline: str = Field(description="笑话的妙语")
    rating: int = Field(description="1-10分评分")

class Data(BaseModel):
    jokes: List[Joke]  # 笑话列表

class User(TypedDict):
    """
    讲一个笑话
    """
    setup : Annotated[str,...,"这个笑话的开头"]
    punchline: str = Annotated[str,...,"笑话的妙语"]
    rating: int = Annotated[Optional[int],None,"1-10分评分"]
class Response(BaseModel):
    """
    用于对用户查询的对话响应
    """
    content : str = Field(description="用于对用户查询的对话响应")

# 结构化输出
# model_with_structured = model.with_structured_output(User,include_raw=True)
json_schema = {
    "title": "joke",
    "description": "给用户讲一个笑话。",
    "type": "object",
    "properties": {
        "setup": {
            "type": "string",
            "description": "这个笑话的开头",
        },
        "punchline": {
            "type": "string",
            "description": "这个笑话的妙语",
        },
        "rating": {
            "type": "integer",
            "description": "从1到10分，给这个笑话评分",
            "default": None,
        },
    },
    "required": ["setup", "punchline"],
}
class FinalResponse(BaseModel):
    """
    最终回复，选择合适的输出结果
    """
    final_output: Union[Joke, Response]

model_with_structured = model.with_structured_output(FinalResponse)
result = model_with_structured.invoke(message)

print("✅ 完整结构：", result)

# # 遍历笑话列表
# for i, joke in enumerate(result.jokes):
#     print(f"\n--- 笑话 {i+1} ---")
#     print("开头：", joke.setup)
#     print("笑点：", joke.punchline)
#     print("评分：", joke.rating)