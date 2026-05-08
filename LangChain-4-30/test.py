import os

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import PromptTemplate, ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI

load_dotenv(override=True)
# 1. 模型配置
model = ChatOpenAI(
    model="deepseek-chat",
    api_key=os.environ.get("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com/v1",
    temperature=0.1
)
# Runnable 示例
prompt_template = PromptTemplate(
    template="介绍{city}的历史!",
    input_variable=["city"],
)
prompt_template = PromptTemplate.from_template("将文本从{language_from}翻译为{language_to}")
# 实例化
print(prompt_template.invoke({"language_from": "英文", "language_to": "中文"}))
# 处理聊天消息的模版



chat_prompt_template = ChatPromptTemplate(
    [
        ("system", "将文本从{language_from}翻译为{language_to}"),
        MessagesPlaceholder("msgs"), #消息占位符
        ("user", "{text}")
    ]
)
# message = chat_prompt_template.invoke(
#     {"language_from": "英文",
#      "language_to": "中文",
#      "text": "hello world"
#      })
# 消息占位符
message_placeholder = [
    HumanMessage(content="hi!what is your name?"),
    AIMessage(content="你好，")
]
chain = chat_prompt_template | model
chain.invoke(
    {"language_from": "英文",
     "language_to": "中文",
     "text": "hi!what is your age?",
     "msgs":message_placeholder,
     }
).pretty_print()