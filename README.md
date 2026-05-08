

Based on the project code map, I can see this is a LangChain learning warehouse project. Let me write a comprehensive README for this repository.

# LangChain 学习仓库

## 项目简介

这是一个 LangChain 学习仓库，包含了 LangChain 框架各个版本的功能演示和实践代码。仓库旨在帮助开发者学习和掌握 LangChain 的核心功能，包括工具定义、结构化输出、向量存储、RAG 应用等多个方面。

## 项目结构

```
langchain-learning-warehouse/
├── LangChain/                    # 基础功能示例
│   ├── DefineTool.py            # 自定义工具定义
│   ├── StructurdOutputData.py   # 结构化输出
│   ├── bindingTool.py           # 工具绑定
│   ├── muiltplyTalk.py          # 多轮对话
│   ├── streamOutput.py          # 流式输出
│   └── ...
├── LangChain-4-30/              # LangChain 4.30 版本示例
│   ├── test.py
│   ├── test2.py ~ test6.py
│   └── .env
├── LangChain-5-4/              # LangChain 5.4 版本示例
│   ├── test1.py                # 结构化输出示例 (Joke)
│   ├── test2.py
│   ├── test3-textSplitter.py   # 文本分割
│   ├── test4.py                # Embedding 示例
│   └── .env
├── LangChain-5-5/              # LangChain 5.5 版本示例
│   ├── test1.py                # 过滤函数示例
│   ├── test2.py
│   └── .env
├── LangChain-5-6/              # LangChain 5.6 版本示例
│   ├── test1.py
│   ├── test2.py
│   ├── test3.py                # Chain 定义示例
│   └── .env
└── RAGdemo/                    # RAG 应用示例
    └── test.py
```

## 主要功能模块

### 1. 工具定义 (DefineTool.py)

演示如何使用 `@tool` 装饰器定义自定义工具，支持 Pydantic 模型作为参数校验。

```python
class AddInput(BaseModel):
    # 工具输入参数定义

@tool(args_schema=AddInput)
def add(a: Annotated[int, ...], b: Annotated[int, ...]) -> int:
    """简单的加法工具"""
    return a + b
```

### 2. 结构化输出 (StructurdOutputData.py)

展示如何使用 Pydantic 模型实现结构化输出，包括：

- `Joke` - 笑话数据模型
- `Data` - 通用数据模型
- `User` - 用户类型定义
- `Response` - 响应模型
- `FinalResponse` - 最终响应模型

### 3. 工具绑定 (bindingTool.py)

演示如何绑定多个工具供 LLM 使用：

```python
@tool
def add(a: Annotated[int, ...], b: Annotated[int, ...]) -> int:
    return a + b

@tool
def multiply(a: Annotated[int, ...], b: Annotated[int, ...]) -> int:
    return a * b
```

### 4. 文本处理 (test3-textSplitter.py)

文本分割器的使用示例，用于将长文本分割成适合处理的块。

### 5. RAG 应用 (RAGdemo/)

检索增强生成（RAG）功能的完整示例演示。

## 环境配置

项目使用 `.env` 文件配置环境变量，各子目录可能需要独立配置：

```bash
# 设置 API Key 等环境变量
# 请参考各目录下的 .env.example 或创建 .env 文件
```

## 使用说明

### 安装依赖

```bash
pip install langchain openai pydantic
```

### 运行示例

```bash
# 进入对应的目录
cd LangChain-5-4

# 运行测试文件
python test1.py
```

## 学习路径建议

1. **入门阶段**: 从 `LangChain-4-30/` 目录开始，了解基础概念
2. **工具使用**: 学习 `LangChain/DefineTool.py` 和 `bindingTool.py`
3. **结构化输出**: 参考 `LangChain/StructurdOutputData.py`
4. **高级应用**: 探索 `LangChain-5-6/test3.py` 中的 Chain 定义
5. **RAG 实现**: 学习 `RAGdemo/` 目录下的完整示例

## 依赖要求

- Python 3.8+
- langchain
- openai
- pydantic >= 2.0

## 许可证

本项目仅用于学习交流。

## 贡献

欢迎提交 Issue 和 Pull Request 来完善这个学习仓库。