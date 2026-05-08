import os

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, ToolMessage
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch
# ✅ 修复 1：必须用 pydantic 的 BaseModel 和 Field
from pydantic import BaseModel, Field
from typing import Optional

load_dotenv(override=True)

# 1. 模型配置
model = ChatOpenAI(
    model="deepseek-chat",
    api_key=os.environ.get("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com/v1",
    temperature=0.1
)

# 2. 搜索工具
tool = TavilySearch(
    max_results=3,
    api_key=os.environ.get("TAVILY_API_KEY")
)

# 3. 绑定工具
model_with_tools = model.bind_tools([tool])

# 4. 构造消息
messages = [HumanMessage("成都今天的天气怎么样？")]

# 5. AI 决定调用工具
ai_message = model_with_tools.invoke(messages)
messages.append(ai_message)

# 6. 执行工具
for tool_call in ai_message.tool_calls:
    tool_result = tool.invoke(tool_call["args"])
    tool_msg = ToolMessage(
        content=tool_result,
        tool_call_id=tool_call["id"]
    )
    messages.append(tool_msg)

# 7. ✅ 结构化输出：独立创建，不要用绑定了工具的模型
class SearchResult(BaseModel):
    """结构化搜索结果"""
    query: Optional[str] = Field(default=None, description="搜索查询词")
    finding: Optional[str] = Field(default=None, description="查询结果摘要")

# ✅ 修复 2：国内/第三方模型必须加 method="json_mode"
structured_model = model.with_structured_output(SearchResult, method="json_mode")

# ✅ 修复 3：提示词加入 json 要求（深度求索强制需要）
messages.append(HumanMessage(content="请把以上内容整理成JSON格式返回"))

# 最终调用
result = structured_model.invoke(messages)
print("✅ 结构化输出结果：")
print(result)