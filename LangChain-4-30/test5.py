import os
from dotenv import load_dotenv
from langchain_core.utils.function_calling import tool_example_to_messages
from langchain_openai import ChatOpenAI
from typing import Optional
from pydantic import BaseModel, Field
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

load_dotenv(override=True)

# 大模型
model = ChatOpenAI(
    api_key=os.environ.get("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    model="qwen3.6-flash-2026-04-16",
    temperature=0.1,
    timeout=60,
)

# Pydantic 模型
class Person(BaseModel):
    """一个人的信息"""
    name: Optional[str] = Field(default=None, description="这个人的名字")
    hair_color: Optional[str] = Field(default=None, description="头发颜色")
    skin_color: Optional[str] = Field(default=None, description="肤色")
    height_in_meters: Optional[str] = Field(default=None, description="以米为单位的身高")

class Data(BaseModel):
    """列表数据"""
    people: list[Person] = Field(description="人员列表")

# ---- 关键修改：使用 Data 作为输出 Schema ----
structured_model = model.with_structured_output(schema=Data, method="json_mode")

# ---- 示例列表（保持你的原始定义）----
examples = [
    (
        "海洋是广阔的，蓝色的，他有两万多英尺深",
        Data(people=[]),
    ),
    (
        "小明在跳舞，1.78m的身高看起来很灵活",
        Data(people=[
            Person(name="小明", hair_color=None, skin_color=None, height_in_meters="1.78")
        ]),
    ),
]

# ---- 将示例转换为对话消息序列 ----
example_messages = []
for txt,tool_call in examples:
    if tool_call.people:
        ai_response = "检测到人"
    else:
        ai_response = "未检测到人"
    example_messages.extend(tool_example_to_messages(
        txt,
        [tool_call],
        ai_response=ai_response, #让大语言模型强制转换
    ))
print(example_messages)
for text, data in examples:
    # 注意：AIMessage 内容必须是字符串，所以将 Data 对象序列化为 JSON
    example_messages.extend([
        HumanMessage(content=text),
        AIMessage(content=data.model_dump_json())   # 转为 JSON 字符串
    ])

# ---- 构建包含少样本示例的 Prompt ----
prompt_template = ChatPromptTemplate.from_messages(
    [
        SystemMessage(content="你是专业信息提取助手，从文本中提取所有相关人员的信息，以JSON格式输出。如果提取不到则返回空列表。"),
        MessagesPlaceholder(variable_name="example_messages"),   # 这里会填入示例对话
        ("user", "{new_message}")                                # 真正要提取的用户输入
    ]
)

# ---- 组装 chain 并调用 ----
chain = prompt_template | structured_model

result = chain.invoke({
    "example_messages": example_messages,
    "new_message": "篮球场上，身高两米的中锋王伟默契地将球传给一米七的后卫挚友李明，完成一记绝杀。"
})

print("✅ 提取结果：", result)