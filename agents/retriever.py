import os
from pymongo import MongoClient
from langchain_mongodb import MongoDBAtlasVectorSearch
from langchain_cohere import CohereEmbeddings
from app.db import get_collection
from app.config import settings

collection = get_collection("products")

embeddings = CohereEmbeddings(
    cohere_api_key=settings.COHERE_API_KEY,
    model="embed-english-v3.0"
)

vector_store = MongoDBAtlasVectorSearch(
    collection=collection,
    embedding=embeddings,
    index_name="default",
    text_key="text",
    embedding_key="embedding"
)

def product_retriever(query: str):
    results = vector_store.similarity_search_with_score(query, k=3)

    return results
