from typing import Tuple, List

from langchain_core.tools import StructuredTool
from pydantic import BaseModel, Field


class AddInput(BaseModel):
    a:int = Field(description="第一个整数")
    b:int = Field(description="第二个整数")

def add(a : int, b : int) -> Tuple[str, List[int]]:
    """
    :param a:
    :param b:
    :return:
    """
    # 结果
    nums = [a,b]
    # 过程
    content = f"{nums}结果是{a+b}"
    return content, nums

add_toolr = StructuredTool.from_function(
    func=add,
    name="Add",
    description="两数相加",
    args_schema=AddInput,
    response_format="content_and_artifact"
)
print(add_toolr.invoke({
    "name": "Add",
    "args":{"a":1,"b":2},
    "type":"tool_call", #必填
    "id":"111", # 必填 将工具调用结果和调用请求相关连起来
}))
# print(add_toolr.invoke({"a": 2, "b": 3}))
# print(add_toolr.name)