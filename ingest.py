import os

from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma


load_dotenv()


# --------------------------------------------------
# 1. Document path
# --------------------------------------------------


PDF_PATH = "documents/MCP.pdf"

# --------------------------------------------------
# 2. Load PDF
# --------------------------------------------------

print("Loading document...")

loader = PyPDFLoader(PDF_PATH)
documents = loader.load()

print(f"Loaded {len(documents)} pages.")


# --------------------------------------------------
# 3. Split document into chunks
# --------------------------------------------------

print("Splitting document...")

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = text_splitter.split_documents(documents)

print(f"Created {len(chunks)} chunks.")


# --------------------------------------------------
# 4. Create embeddings
# --------------------------------------------------

print("Creating embeddings...")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# --------------------------------------------------
# 5. Store embeddings in Chroma
# --------------------------------------------------

print("Creating Chroma vector database...")

vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="./chroma_db"
)


print("====================================")
print("Document successfully added to RAG!")
print("====================================")

