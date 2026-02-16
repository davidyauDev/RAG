# ingest.py
import os
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

load_dotenv()

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

# 👉 Aquí pones tus productos reales
docs = [
    Document(
        page_content="""
        KISAN NEWTON 3 es una máquina contadora y valorizadora multidivisa
        con selección FITNESS. Cuenta con 2 bolsillos.
        """,
        metadata={
            "producto": "KISAN NEWTON 3",
            "categoria": "Contadora y valorizadora"
        }
    ),
    Document(
        page_content="""
        MAGNER 165 permite conteo mixto de billetes con detección automática
        de falsos y cálculo por denominación.
        """,
        metadata={
            "producto": "MAGNER 165",
            "categoria": "Contadora y valorizadora"
        }
    )
]

vectorstore = Chroma.from_documents(
    docs,
    embeddings,
    persist_directory="./db"
)

vectorstore.persist()

print("✅ Datos indexados correctamente.")
