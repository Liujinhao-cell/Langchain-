import os
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, ToolMessage
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch

load_dotenv(override=True)

# 1. 模型配置
model = ChatOpenAI(
    model="deepseek-chat",
    api_key=os.environ.get("DEEPSEEK_API_KEY"),  # 改回正确key
    base_url="https://api.deepseek.com/v1",
)

# 2. 搜索工具
tool = TavilySearch(
    max_results=10,
    api_key=os.environ.get("TAVILY_API_KEY")  # 变量名统一
)

# 3. 绑定工具（必须传列表！）
model_with_tools = model.bind_tools([tool])

# 4. 构造消息
messages = [HumanMessage("成都今天的天气怎么样？")]

# 5. AI 决定调用工具
ai_message = model_with_tools.invoke(messages)
messages.append(ai_message)

# 6. 执行工具 + 构造 ToolMessage（核心步骤）
for tool_call in ai_message.tool_calls:
    # 调用工具，必须传入参数 args
    tool_result = tool.invoke(tool_call["args"])

    # 必须包装成 ToolMessage！AI才能识别
    tool_msg = ToolMessage(
        content=tool_result,
        tool_call_id=tool_call["id"]
    )
    messages.append(tool_msg)

# 7. AI 根据搜索结果给出最终回答
print(model.invoke(messages).content)