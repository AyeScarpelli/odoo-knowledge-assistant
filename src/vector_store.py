from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

load_dotenv()


def crear_vector_store():

    print("📄 Cargando documentos...")

    loader = PyPDFDirectoryLoader("documents")
    documentos = loader.load()

    print(f"Se encontraron {len(documentos)} páginas.")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150
    )

    chunks = splitter.split_documents(documentos)

    print(f"Se generaron {len(chunks)} fragmentos.")

    print("🧠 Generando embeddings...")

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_store = FAISS.from_documents(
        chunks,
        embeddings
    )

    print("💾 Guardando índice...")

    vector_store.save_local("db")

    print("✅ Base documental creada correctamente.")

    return vector_store