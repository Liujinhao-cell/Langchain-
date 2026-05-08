import os
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from typing_extensions import Annotated

from langchain_core.tools import tool

load_dotenv(override=True)


@tool
def add(
        a: Annotated[int, ..., "第一个整数"],
        b: Annotated[int, ..., "第二个整数"]
) -> int:
    """加法计算"""
    return a + b


@tool
def multiply(
        a: Annotated[int, ..., "第一个整数"],
        b: Annotated[int, ..., "第二个整数"]
) -> int:
    """乘法计算"""
    return a * b


# 模型配置
model = ChatOpenAI(
    model="deepseek-chat",
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com/v1",
)

# 消息列表
message = [
    HumanMessage("2*3= .. ? 6+6 = .. ?")
]

# 绑定工具
tools = [add, multiply]
model_with_tools = model.bind_tools(tools=tools)

# 第一步：让模型决定调用什么工具
ai_message = model_with_tools.invoke(message)
message.append(ai_message)

for tool_call in ai_message.tool_calls:
    selected_tool = {
        "add": add,
        "multiply": multiply
    }[tool_call["name"]]  # 修复点

    tool_msg = selected_tool.invoke(tool_call)
    message.append(tool_msg)

# 最后调用模型，让它根据工具结果回答
final_answer = model.invoke(message).content
print("最终答案：", final_answer)
