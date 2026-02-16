import os
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_chroma import Chroma

load_dotenv()

app = FastAPI()

# Embeddings
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

# Base vectorial persistente
vectorstore = Chroma(
    persist_directory="./db",
    embedding_function=embeddings
)

retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

# LLM
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

class Question(BaseModel):
    query: str

@app.post("/ask")
def ask(question: Question):

    docs = retriever.invoke(question.query)
    context = "\n".join([doc.page_content for doc in docs])

    prompt = f"""
    Usa únicamente el siguiente contexto para responder.
    
    Contexto:
    {context}
    
    Pregunta:
    {question.query}
    """

    response = llm.invoke(prompt)

    return {
        "answer": response.content,
        "sources": [doc.metadata for doc in docs]
    }
