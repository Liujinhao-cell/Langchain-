import os

from dotenv import load_dotenv
from langchain_core.prompts import (
    ChatPromptTemplate,
    FewShotChatMessagePromptTemplate,
)
from langchain_openai import ChatOpenAI

load_dotenv(override=True)
# 1. 模型配置
model = ChatOpenAI(
    model="deepseek-chat",
    api_key=os.environ.get("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com/v1",
    temperature=0.1
)

examples = [
    {"text": "hi,what is your name?", "output": "你好，你叫什么名字？"},
    {"text": "hi,what is your age?", "output": "你好，你多大了？"},
]

examples_prompt_template = ChatPromptTemplate.from_messages(
    [
        ("user", "{text}"),
        ("ai", "{output}"),
    ]
)

# 构建 FewShot 对象
few_shot_prompt = FewShotChatMessagePromptTemplate(
    examples=examples,
    example_prompt=examples_prompt_template,
)

# 最终模板
chat_prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system", "将文本从 {language_from} 翻译为 {language_to}"),
        few_shot_prompt,
        ("user", "{text}"),
    ]
)

# 测试
chain = chat_prompt_template | model
chain.invoke({
    "language_from": "en",
    "language_to": "zh",
    "text": "hi!what is your name?",
}).pretty_print()
