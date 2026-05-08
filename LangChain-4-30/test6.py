from langchain_community.embeddings import OpenAIEmbeddings
from langchain_community.example_selectors import NGramOverlapExampleSelector
from langchain_community.vectorstores import Chroma
from langchain_core.example_selectors import LengthBasedExampleSelector, SemanticSimilarityExampleSelector, \
    MaxMarginalRelevanceExampleSelector
from langchain_core.prompts import PromptTemplate, FewShotPromptTemplate


examples = [
{"input": "happy", "output": "sad"},
{"input": "tall", "output": "short"},
{"input": "energetic", "output": "lethargic"},
{"input": "sunny", "output": "gloomy"},
{"input": "windy", "output": "calm"},
]
examples2 = [
{"input": "See Spot run.", "output": "看⻅Spot跑。"},
{"input": "My dog barks.", "output": "我的狗叫。"},
{"input": "Spot can run.", "output": "Spot可以跑。"},
]
example_prompt = PromptTemplate.from_template("Input : {input}\nOutput : {output}")
# 示例选择器
# example_selector = LengthBasedExampleSelector(
#     examples=examples,
#     example_prompt=example_prompt,
#     max_length=25,
#     # ⽤于获取字符串⻓度的函数，⽤于确定包含哪些⽰例。
#     # 如果没有指定，它是作为默认值提供的。
#     # 该函数返回⼀个整数，表⽰字符串中由换⾏符或空格分隔的“单词”数量
#     # get_text_length: Callable[[str], int] = lambda x: len(re.split("\n| ",x))
# )
# example_selector = SemanticSimilarityExampleSelector.from_examples(
#     examples=examples,
#     OpenAIEmbeddings(model="text-embedding-3-large")
#     # 存储向量
#     Chroma,
#     k=1,
# )
## MMR
# example_selector = MaxMarginalRelevanceExampleSelector.from_examples(
#     examples,
#     OpenAIEmbeddings(model="text-embedding-3-large"),
#     # 存储向量
#     Chroma,
#     k=1,# 生成示例数量
#
# )
## ngram 文本重叠度 词 语义
example_selector = NGramOverlapExampleSelector(
    examples=examples2,
    example_prompt=example_prompt,
    threshold=0.0, # 阈值 <0:全列表  >1:空列表
)

# few_shot_prompt = FewShotPromptTemplate(
#     example_selector=example_selector,
#     example_prompt=example_prompt,
#     prefix="输出每个输入的反义词，",
#     suffix="Input: {adjective}\nOutput:",
#     input_variables=["adjective"],
# )
few_shot_prompt = FewShotPromptTemplate(
    example_selector=example_selector,
    example_prompt=example_prompt,
    prefix="给出相关词的翻译，",
    suffix="Input: {adjective}\nOutput:",
    input_variables=["adjective"],
)
print(few_shot_prompt.invoke({"adjective": "worried"}).to_messages()[0].content)