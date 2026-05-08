from langchain_community.document_loaders import UnstructuredMarkdownLoader
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_text_splitters import CharacterTextSplitter

# 定义嵌⼊模型
embeddings = OpenAIEmbeddings(model="text-embedding-3-large")
# 内存存储初始化
vector_store = InMemoryVectorStore(embedding=embeddings)
# markdown加载器
md_loader = UnstructuredMarkdownLoader("./docs/markdown/python基础语法.md",mode="single")

data = md_loader.load()

text_splitter = CharacterTextSplitter.from_tiktoken_encoder(
    encoding_name="cl100k_base",
    chunk_size=100,
    chunk_overlap=20,
)
docs = text_splitter.split_documents(data)
ids = vector_store.add_documents(docs)
print(f"共有{len(docs)}个文档，编排了{len(ids)}个索引")
print(f"前三个文档的索引：{ids[:3]}")

doc_2 = vector_store.get_by_ids(ids[:2])
print(doc_2)
vector_store.delete(ids=ids[:2])
# 根据余弦相似度
search_docs = vector_store.similarity_search(query="python语法",k=2)
for doc in search_docs:
    print(doc.page_content)

def _filter_function(doc : Document) -> bool :
    return doc.metadata.get("source") == "/docs/markdown/python基础语法.md"

search_docs = vector_store.similarity_search(query="python语法",k=2,filter=_filter_function)
for doc in search_docs:
    print(doc.page_content)
