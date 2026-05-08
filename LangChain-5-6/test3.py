# 定义嵌⼊模型
from typing import List

from langchain_classic.chains.base import Chain
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings
from langchain_redis import RedisConfig, RedisVectorStore

embeddings = OpenAIEmbeddings(model="text-embedding-3-large")
config = RedisConfig(
    index_name="qa",
    redis_url="redis://:Lcx20041228@47.118.20.7:6379",
    metadata_schema=[
        {"name": "category", "type": "tag"},  # 添加索引字段：分类
        {"name": "num", "type": "numeric"},  # 添加索引字段：编号
    ]
)
vector_store = RedisVectorStore(
    embeddings=embeddings,
    config=config,
)
retriever = vector_store.as_retriever(search_kwargs={"k": 2})


@Chain
def retriever(query: str) -> List[Document]:
    return vector_store.similar_search(query=query, k=2)


search_doc = retriever.invoke("项目介绍")
for doc in search_doc:
    print(doc.page_content)
