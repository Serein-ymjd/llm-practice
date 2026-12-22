from typing import TypedDict,Annotated

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langgraph.graph import StateGraph,START,END
from langchain_core.documents import Document
from models import get_lc_qwen_llm_client
from qdrant_retriever import get_retriever


# 任务1
# 1. 设计工具节点 qdrant
class QdrantState(TypedDict):
    query: str
    documents: list[Document]
    answer: str

def qdrant_node(s: QdrantState):
    retriever = get_retriever(top_k=2, host="<internal-host>")
    documents = retriever.invoke(s['query'])

    return {"documents": documents}


def llm_node(s: QdrantState):
    llm = get_lc_qwen_llm_client("qwen3.8-max")

    prompt = PromptTemplate.from_template("""
        你是大语言模型的助手，参考上下文，使用简洁的方式，回答用户问题：
        上下文：
        {context}
        
        用户问题：
        {query}
        """)
    answer_chain = prompt  | llm | StrOutputParser()
    answer  = answer_chain.invoke({"query":s['query'],
                                   'context':"\n".join(d.metadata['answer'] for d in s['documents'])})
    return {"answer":answer}

# 2. 设计图、编译图
g = (
    StateGraph(QdrantState)
    .add_node("qdrant_node", qdrant_node)
    .add_node("llm_node",llm_node)
    .add_edge(START,"qdrant_node")
    .add_edge("qdrant_node","llm_node")
    .add_edge("llm_node",END)
).compile()

if __name__ == '__main__':
    final_state = g.invoke({"query":"急性心肌梗死的典型症状有哪些"})
    print(final_state['answer'])