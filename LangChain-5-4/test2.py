from langchain_community.document_loaders import PyPDFLoader, UnstructuredMarkdownLoader
from langchain_core.documents import Document
documents = [
    # 一个document 表示较大文档的某一页
Document(
    # 内容
    page_content="狗是忠实的伙伴",
    # 元数据字典
    # 原数据属性可以包含什么
    metadata ={"source":"pets-doc"},
),Document(
    # 内容
    page_content="猫是忠实的伙伴",
    # 元数据字典
    # 原数据属性可以包含什么
    metadata ={"source":"pets-doc"},
)]
# # 文档加载器 默认按页进行拆分
# loader = PyPDFLoader(file_path="./docs/pdf/4.LangChain 能力详解.pdf")
# # 生成文档列表
# docs = loader.load()
# print(f"PDF文档信息:{len(docs)}\n")
# print(f"第一页文本内容：\n{docs[0].page_content[:200]}")
# print(f"第一页的原数据字典是:\n{docs[0].metadata}")

# markdown加载器
md_loader = UnstructuredMarkdownLoader("./docs/markdown/python基础语法.md",mode="elements")
docs = md_loader.load()
print(f"MD文档总页数:\n{len(docs)}\n")
print(f"第一页文本内容：\n{docs[0].page_content[:200]}")
print(f"第一页的原数据字典是:\n{docs[0].metadata}")

# Image：图像。使⽤ ![alt text](image-url) 语法插⼊的图⽚。
# • Title：标题。这⾥包含了⼀级、⼆级、三级等标题。
# • ListItem：列表项。以 - , * , + 开头的⽆序列表项，或以 1. , 2. 等开头的有序列表项。
# • Table：表格。使⽤ | 和 - 语法创建的表格。
# • NarrativeText：叙述性⽂本。⼀个或多个连续的段落。
# • UncategorizedText：未分类⽂本。通常是：表格中的脚注或注释、图⽚下⽅的简短说明、项⽬
# 符号中⾮常简短的词组、⽂档⻚眉/⻚脚中的⽇期或⻚码等元数据。

print(f"当前md文档的所有分类:{set(docs.metedata["category"] for doc in docs)}")