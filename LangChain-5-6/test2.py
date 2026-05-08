import os
from dotenv import load_dotenv
from pinecone import Pinecone

load_dotenv(override=True)
pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))

# 直接删除！不管存在不存在，强制执行
try:
    pc.delete_index("qa")
    print("✅ 成功删除 qa 索引！")
except:
    print("ℹ️ 索引不存在，跳过删除")