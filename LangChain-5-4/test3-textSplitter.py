from langchain_community.document_loaders import UnstructuredMarkdownLoader
from langchain_text_splitters import CharacterTextSplitter, RecursiveCharacterTextSplitter, PythonCodeTextSplitter

# markdown加载器
md_loader = UnstructuredMarkdownLoader("./docs/markdown/python基础语法.md",mode="single")

data = md_loader.load()

# 分割器
# text_spliter = CharacterTextSplitter(
#     separator="\n\n", # “\n\n" "
#     chunk_size=100,
#     chunk_overlap=20,  # 块重叠大小
#     length_function=len, # 测量字符长度的函数
#     is_separator_regex=False, # 正则表达式
# )
# tiktoken 分词器
# text_spliter = CharacterTextSplitter.from_tiktoken_encoder(
#     encoding_name="cl100k_base", # 编码方式
#     chunk_size=100,
#     chunk_overlap=20,  # 块重叠大小
# )
# 递归文本分隔器
# text_spliter = RecursiveCharacterTextSplitter.from_tiktoken_encoder(
#     encoding_name="cl100k_base", # 编码方式
#     chunk_size=100,
#     chunk_overlap=20,  # 块重叠大小
# )

text_spliter = RecursiveCharacterTextSplitter(
    separators=["\n\n","\n"," "], # “\n\n" "
    chunk_size=100,
    chunk_overlap=20,  # 块重叠大小
    length_function=len, # 测量字符长度的函数
    is_separator_regex=False, # 正则表达式
)

# documents = text_spliter.split_documents(data)
# for document in documents[:10]:
#     print("*"*30)
#     print(document)
# 字符串⽂档
PYTHON_CODE = """
def hello_world():
print("Hello, World!")
def hello_python():
print("Hello, Python!")
"""
# 特殊文本的分割
spliter = PythonCodeTextSplitter(
    chunk_size=100,
    chunk_overlap=20,
)
python_docs = spliter.create_documents([PYTHON_CODE])
for python_doc in python_docs:
    print(python_doc)

