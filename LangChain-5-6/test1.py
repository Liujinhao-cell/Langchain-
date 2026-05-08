import os

from dotenv import load_dotenv
from langchain_community.document_loaders import UnstructuredMarkdownLoader
from langchain_community.embeddings import ZhipuAIEmbeddings
from langchain_openai import OpenAIEmbeddings
from langchain_pinecone import PineconeVectorStore
from langchain_text_splitters import CharacterTextSplitter
from pinecone import ServerlessSpec, Pinecone

load_dotenv(override=True)
# 建⽴索引
pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
index_name = "qa2025"
if not pc.has_index(index_name):
    pc.create_index(
        name=index_name,  # 索引名称
        dimension=2048,  # 尺⼨，表⽰向量维度，需要和嵌⼊模型维度⼀致
        metric="cosine",  # 度量⽅式，cosine 表⽰余弦相似度
        spec=ServerlessSpec(
            cloud="aws",  # 亚⻢逊云
            region="us-east-1"  # 区域
        ),
    )
index = pc.Index(index_name)

# embeddings = OpenAIEmbeddings(model="text-embedding-3-large")
embeddings = ZhipuAIEmbeddings(
    model="embedding-3",  # 智谱官方向量模型
    api_key=os.getenv("ZHIPU_API_KEY")  # 从环境变量读取
)
# Pinecone 向量库
vector_store = PineconeVectorStore(
    embedding=embeddings,
    index=index,
)

# # markdown加载器
# md_loader = UnstructuredMarkdownLoader("./docs/markdown/python基础语法.md",mode="single")
#
# data = md_loader.load()
#
# text_splitter = CharacterTextSplitter.from_tiktoken_encoder(
#     encoding_name="cl100k_base",
#     chunk_size=100,
#     chunk_overlap=20,
# )
#
# docs = text_splitter.split_documents(data)
#
# for i,doc in enumerate(docs,start=1):
#     doc.metadata["category"] = "QA"
#     doc.metadata["num"] = i
#
# ids = vector_store.add_documents(documents=docs)
#
# print(f"编制了{len(ids)}个索引")
# print(f"第三个索引是：{ids[:3]}")
# # 全量删除
# vector_store.delete(delete_all=True)
# # 删除指定id的⽂档列表
# delete_ids = []
# vector_store.delete(ids=delete_ids)
# 搜索文档
search_docs = vector_store.similarity_search(query="python字典",k=2)
for doc in search_docs:
    print("*" * 30)
    print(f"内容是{doc.page_content}")
    print(f"元数据是{doc.metadata}")


