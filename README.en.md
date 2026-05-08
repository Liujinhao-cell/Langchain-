# LangChain Learning Repository

## Project Overview

This is a LangChain learning repository containing practical code examples and demonstrations of various features across different versions of the LangChain framework. The repository is designed to help developers learn and master core LangChain functionalities, including tool definition, structured output, vector storage, RAG applications, and more.

## Project Structure

```
langchain-learning-warehouse/
├── LangChain/                    # Basic feature examples
│   ├── DefineTool.py            # Custom tool definition
│   ├── StructuredOutputData.py  # Structured output
│   ├── bindingTool.py           # Tool binding
│   ├── multipleTalk.py          # Multi-turn dialogue
│   ├── streamOutput.py          # Streamed output
│   └── ...
├── LangChain-4-30/              # LangChain 4.30 version examples
│   ├── test.py
│   ├── test2.py ~ test6.py
│   └── .env
├── LangChain-5-4/               # LangChain 5.4 version examples
│   ├── test1.py                # Structured output example (Joke)
│   ├── test2.py
│   ├── test3-textSplitter.py   # Text splitting
│   ├── test4.py                # Embedding example
│   └── .env
├── LangChain-5-5/               # LangChain 5.5 version examples
│   ├── test1.py                # Filter function example
│   ├── test2.py
│   └── .env
├── LangChain-5-6/               # LangChain 5.6 version examples
│   ├── test1.py
│   ├── test2.py
│   ├── test3.py                # Chain definition example
│   └── .env
└── RAGdemo/                     # RAG application example
    └── test.py
```

## Key Functional Modules

### 1. Tool Definition (DefineTool.py)

Demonstrates how to define custom tools using the `@tool` decorator with Pydantic models for input validation.

```python
class AddInput(BaseModel):
    # Tool input parameter definition

@tool(args_schema=AddInput)
def add(a: Annotated[int, ...], b: Annotated[int, ...]) -> int:
    """Simple addition tool"""
    return a + b
```

### 2. Structured Output (StructuredOutputData.py)

Shows how to implement structured output using Pydantic models, including:

- `Joke` - Joke data model
- `Data` - Generic data model
- `User` - User type definition
- `Response` - Response model
- `FinalResponse` - Final response model

### 3. Tool Binding (bindingTool.py)

Demonstrates how to bind multiple tools for use by an LLM:

```python
@tool
def add(a: Annotated[int, ...], b: Annotated[int, ...]) -> int:
    return a + b

@tool
def multiply(a: Annotated[int, ...], b: Annotated[int, ...]) -> int:
    return a * b
```

### 4. Text Processing (test3-textSplitter.py)

Example usage of text splitters to divide long texts into manageable chunks.

### 5. RAG Application (RAGdemo/)

Complete demonstration of Retrieval-Augmented Generation (RAG) functionality.

## Environment Configuration

The project uses `.env` files to configure environment variables. Each subdirectory may require its own configuration:

```bash
# Set environment variables such as API keys
# Refer to .env.example in each directory or create your own .env file
```

## Usage Instructions

### Install Dependencies

```bash
pip install langchain openai pydantic
```

### Run Examples

```bash
# Navigate to the target directory
cd LangChain-5-4

# Run the test file
python test1.py
```

## Learning Path Recommendations

1. **Beginner Stage**: Start with `LangChain-4-30/` to understand core concepts.
2. **Tool Usage**: Study `LangChain/DefineTool.py` and `bindingTool.py`.
3. **Structured Output**: Review `LangChain/StructuredOutputData.py`.
4. **Advanced Applications**: Explore Chain definitions in `LangChain-5-6/test3.py`.
5. **RAG Implementation**: Learn from the complete example in `RAGdemo/`.

## Requirements

- Python 3.8+
- langchain
- openai
- pydantic >= 2.0

## License

This project is intended solely for learning and educational purposes.

## Contributions

Issues and pull requests are welcome to help improve this learning repository.