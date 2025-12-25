from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import (
    RunnablePassthrough,
    RunnableParallel,
)
from langchain_core.runnables import RunnableLambda

from agents.prompts import standalone_question_prompt, answer_prompt
from agents.retriever import product_retriever
from app.config import settings

from agents.schemas import LuxoraResponse


# ---------- LLM ----------
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key=settings.GEMINI_API_KEY,
    temperature=0.3,
    max_output_tokens=1024,
)


# ---------- Chains ----------

standalone_question_chain = (
    RunnableLambda(lambda x: {"question": x["question"]})
    | standalone_question_prompt
    | llm
    | StrOutputParser()
)


def retrieve_context(standalone_question: str) -> str:
    docs_with_scores = product_retriever(standalone_question)

    THRESHOLD = 0.65

    filtered_docs = [
        doc.page_content for doc, score in docs_with_scores if score >= THRESHOLD
    ]

    if not filtered_docs:
        return ""
    return "\n\n".join(filtered_docs)


retriever_chain = RunnableLambda(lambda x: retrieve_context(x["standalone_question"]))

structured_llm = llm.with_structured_output(LuxoraResponse)

answer_chain = answer_prompt | structured_llm


final_chain = (
    RunnableParallel(
        {
            "standalone_question": standalone_question_chain,
            "original_input": RunnablePassthrough(),
        }
    )
    | RunnableParallel(
        {
            "context": retriever_chain,
            "question": lambda x: x["original_input"]["question"],
        }
    )
    | answer_chain
)
