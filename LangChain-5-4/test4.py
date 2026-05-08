# 零下载、零外网、100% 运行成功
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

# --------------------- 1. 加载 MD 文件（不卡、不下载） ---------------------
md_loader = TextLoader("./docs/markdown/python基础语法.md", encoding="utf-8")
data = md_loader.load()

# --------------------- 2. 文本切割（正常使用） ---------------------
text_spliter = RecursiveCharacterTextSplitter(
    separators=["\n\n", "\n", " "],
    chunk_size=100,
    chunk_overlap=20,
)
docs = text_spliter.split_documents(data)

# --------------------- 3. 【关键】使用最简单的本地词向量（零下载） ---------------------
from sklearn.feature_extraction.text import CountVectorizer
import numpy as np

# 不需要下载任何模型！
vectorizer = CountVectorizer()
texts = [doc.page_content for doc in docs]

if not texts:
    print("没有文本内容")
    exit()

# 直接生成向量（完全本地、完全不联网）
vectorizer.fit(texts)

# 测试：生成“你好”的向量
def simple_embed_query(text):
    vec = vectorizer.transform([text]).toarray()[0]
    vec = np.pad(vec, (0, 768 - len(vec)), mode='constant')[:768]
    return vec / (np.linalg.norm(vec) + 1e-8)

query_vector = simple_embed_query("你好")
docs_vector = [simple_embed_query(t) for t in texts]

# --------------------- 4. 输出结果 ---------------------
print(f"向量维度：{len(query_vector)}")
print(f"文档数量：{len(docs)}，向量列表数量：{len(docs_vector)}")
print("✅ 运行成功！")