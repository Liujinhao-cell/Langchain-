import os
import asyncio
from typing import Iterator, List

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI

load_dotenv(override=True)

llm = ChatOpenAI(
    api_key=os.environ.get("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    model="qwen3.6-flash-2026-04-16",
    temperature=0.7,
    max_tokens=None,
    timeout=30,
    max_retries=3,
)
parser = StrOutputParser()
# 自定义生成器
def split_into_list(input: Iterator[str]) -> Iterator[List[str]]:
  buffer = ""
  for line in input:
      buffer += line
      while "。" in buffer:
          stop_index = buffer.index("。")
          # yield 用于创造生成器
          yield [buffer[:stop_index].strip()]
          buffer = buffer[stop_index+1:]
  yield [buffer.strip()]

chain = llm | parser | split_into_list
message=[
    HumanMessage(content="请写作文50字,每句话用中文句号隔开")
]
chunks = []
for chunk in chain.stream(message):
    if chunk:
        # AIMessageChunk
        # chunks.append(chunk)
        print(chunk,end="|",flush=True)

# print(chunks)

# async def async_stream():
#     print("AI 开始异步写作：")
#     async for chunk in llm.astream(message):
#         content = chunk.content
#         if content:
#             print(content, end="", flush=True)
#
# # 运行异步主函数
# if __name__ == "__main__":
#     asyncio.run(async_stream())