import redis
from langchain_community.document_loaders import UnstructuredMarkdownLoader
from langchain_openai import OpenAIEmbeddings
from langchain_redis import RedisConfig, RedisVectorStore
from langchain_text_splitters import RecursiveCharacterTextSplitter
from redisvl.query.filter import Tag, Num

redis_url = "redis://:Lcx20041228@47.118.20.7:6379"
# 定义Redis客⼾端
redis_client = redis.from_url(redis_url)
# Ping
print(redis_client.ping())
# 初始化redis向量存储
embeddings = OpenAIEmbeddings(model="text-embedding-3-large")

md_loader = UnstructuredMarkdownLoader("./docs/markdown/python基础语法.md",mode="single")

data = md_loader.load()

text_spliter = RecursiveCharacterTextSplitter(
    separators=["\n\n","\n"," "], # “\n\n" "
    chunk_size=100,
    chunk_overlap=20,  # 块重叠大小
    length_function=len, # 测量字符长度的函数
    is_separator_regex=False, # 正则表达式
)

docs = text_spliter.split_documents(data)

for i,doc in enumerate(docs,start=1):
    doc.metadata["category"] = "QA"
    doc.metadata["num"] = i

config = RedisConfig(
    index_name="qa",
    redis_url="redis://:Lcx20041228@47.118.20.7:6379",
    metadata_schema=[
        {"name":"category","type":"tag"}, #添加索引字段：分类
        {"name":"num","type":"numeric"}, #添加索引字段：编号
    ]
)

vector_store = RedisVectorStore(
    embeddings=embeddings,
    config=config,
)
# CRUD
#add
ids = vector_store.add_documents(documents=docs)
print(f"第三个索引是：{ids[:3]}")
vector_store.get_by_ids(["01K4Q0A3DSQVZBRFKJD5MS25HG"])
#delete
vector_store.drop_keys(["qa-01K4Q0A3DSQVZBRFKJD5MS25HG"])
vector_store.index.delete(drop=True)
# search
filter_condition = (Tag("category") == "QA") & (Num("num") > 6)

search_doc = vector_store.similarity_search_with_score(query="项目介绍",k=2,filter=filter_condition)

for doc,score in search_doc:
    print(doc.metadata)
    print(doc.page_content)
    print(score)

### MMR 搜索
vector_store.max_marginal_relevance_search(
    query="项目介绍",
    k=2,
    filter=filter_condition,
    fetch_k=10,
)






