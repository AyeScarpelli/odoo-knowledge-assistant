from dotenv import load_dotenv

from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

load_dotenv()


def cargar_vector_store():

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_store = FAISS.load_local(
        "db",
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vector_store


def buscar_contexto(historial, pregunta, k=4):

    vector_store = cargar_vector_store()

    # Tomamos los últimos mensajes para dar contexto
    historial_texto = ""

    for mensaje in historial[-4:]:
        historial_texto += f"{mensaje['role']}: {mensaje['content']}\n"

    consulta = f"""
Historial de la conversación:

{historial_texto}

Pregunta actual:

{pregunta}
"""

    resultados = vector_store.similarity_search(
        consulta,
        k=k
    )

    contexto = "\n\n".join(
        doc.page_content for doc in resultados
    )

    return contexto