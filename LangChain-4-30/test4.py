# 1. 模型配置
import os
from dataclasses import Field
from typing import Optional, List

from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate, FewShotPromptTemplate
from langchain_openai import ChatOpenAI
from pydantic import BaseModel

load_dotenv(override=True)

model = ChatOpenAI(
    model="deepseek-chat",
    api_key=os.environ.get("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com/v1",
    temperature=0.1
)
# 消息根据提示词模版去写
# few_shot_prompt = FewShotChatMessagePromptTemplate(
#     examples=examples,
#     example_prompt=examples_prompt_template,
# )
# 文本提示词
example_prompt = PromptTemplate.from_template("Question:{question}\n{answer}")
examples = [
    {
        "question": "李⽩和杜甫，谁更⻓寿？",
        "answer": """
是否需要后续问题：是的。
后续问题：李⽩享年多少岁？
中间答案：李⽩享年61岁。
后续问题：杜甫享年多少岁？
中间答案：杜甫享年58岁。
所以最终答案是：李⽩
"""
    },
    {
        "question": "腾讯的创始⼈什么时候出⽣？",
        "answer": """
是否需要后续问题：是的。
后续问题：腾讯的创始⼈是谁？
中间答案：腾讯由⻢化腾创⽴。
后续问题：⻢化腾什么时候出⽣？
中间答案：⻢化腾出⽣于1971年10⽉29⽇。
所以最终答案是：1971年10⽉29⽇
""",
    },
    {
        "question": "孙中⼭的外祖⽗是谁？",
        "answer": """
是否需要后续问题：是的。
后续问题：孙中⼭的⺟亲是谁？
中间答案：孙中⼭的⺟亲是杨太夫⼈。
后续问题：杨太夫⼈的⽗亲是谁？
中间答案：杨太夫⼈的⽗亲是杨胜辉。
所以最终答案是：杨胜辉
""",
    },
    {
        "question": "电影《红⾼粱》和《霸王别姬》的导演来⾃同⼀个国家吗？",
        "answer": """
是否需要后续问题：是的。
后续问题：《红⾼粱》的导演是谁？
中间答案：《红⾼粱》的导演是张艺谋。
后续问题：张艺来⾃哪⾥？
中间答案：中国。
后续问题：《霸王别姬》的导演是谁？
中间答案：《霸王别姬》的导演是陈凯歌。
后续问题：陈凯歌来⾃哪⾥？
中间答案：中国。
所以最终答案是：是
""",
    },
]
# 文本提示词单样本
few_shot_prompt = FewShotPromptTemplate(
    examples=examples,
    example_prompt=example_prompt,
    suffix="Question:{input}",  # 表示放在实例后的模版字符串
    input_variables=["input"],
)


class Person(BaseModel):
    """一个人的信息"""
    name: Optional[str] = Field(default=None, description="这个人的名字")
    hair_color: Optional[str] = Field(default=None, description="头发颜色")
    skin_color: Optional[str] = Field(default=None, description="肤色")
    height_in_meters: Optional[str] = Field(default=None, description="以米为单位的身高")


class Data(BaseModel):
    """
    人员列表数值
    """
    people: Optional[List[Person]] = Field(description="人员列表")

# print(few_shot_prompt.invoke({"input":"《教⽗》和《星球⼤战》的导演来⾃同⼀个国家吗？"}).to_messages())
chain = few_shot_prompt | model
chain.invoke({"input": "《教⽗》和《星球⼤战》的导演来⾃同⼀个国家吗？"}).pretty_print()
