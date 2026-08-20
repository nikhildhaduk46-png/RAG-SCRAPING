import os
import tempfile
 
import streamlit as st
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_groq import ChatGroq
 
load_dotenv()
 
# --------------------------------------------------
# Page config
# --------------------------------------------------
 
st.set_page_config(
    page_title="RAG PDF Assistant",
    page_icon="📄",
    layout="wide",
)
 
PERSIST_DIR = "./chroma_db"
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
LLM_MODEL = "qwen/qwen3.6-27b"
 
# --------------------------------------------------
# Guard: make sure the Groq API key is present
# --------------------------------------------------
 
if not os.getenv("GROQ_API_KEY"):
    st.error(
        "GROQ_API_KEY not found. Create a file named `.env` (not `_env`) "
        "in the same folder as this app, containing:\n\n"
        "GROQ_API_KEY=your_key_here"
    )
    st.stop()
 
# --------------------------------------------------
# Cached resources
# --------------------------------------------------
 
@st.cache_resource(show_spinner=False)
def get_embeddings():
    return HuggingFaceEmbeddings(model_name=EMBED_MODEL)
 
 
@st.cache_resource(show_spinner=False)
def get_llm():
    return ChatGroq(model=LLM_MODEL, temperature=0)
 
 
def get_vectorstore():
    return Chroma(
        persist_directory=PERSIST_DIR,
        embedding_function=get_embeddings(),
    )
 
 
def db_exists():
    return os.path.isdir(PERSIST_DIR) and len(os.listdir(PERSIST_DIR)) > 0
 
 
# --------------------------------------------------
# Ingestion logic (from ingest.py)
# --------------------------------------------------
 
def ingest_pdf(uploaded_file):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded_file.read())
        tmp_path = tmp.name
 
    status = st.status("Processing document...", expanded=True)
 
    try:
        status.write("Loading PDF...")
        loader = PyPDFLoader(tmp_path)
        documents = loader.load()
        status.write(f"Loaded {len(documents)} pages.")
 
        status.write("Splitting into chunks...")
        splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        chunks = splitter.split_documents(documents)
        status.write(f"Created {len(chunks)} chunks.")
 
        status.write("Creating embeddings and storing in Chroma...")
        Chroma.from_documents(
            documents=chunks,
            embedding=get_embeddings(),
            persist_directory=PERSIST_DIR,
        )
 
        status.update(label="Document added to knowledge base ✅", state="complete", expanded=False)
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
 
 
# --------------------------------------------------
# Chat / retrieval logic (from chat.py)
# --------------------------------------------------
 
def answer_question(question: str) -> str:
    vectorstore = get_vectorstore()
    retriever = vectorstore.as_retriever(search_kwargs={"k": 4})
    docs = retriever.invoke(question)
 
    context = "\n\n".join(doc.page_content for doc in docs)
 
    prompt = f"""
You are a document-based question answering assistant.
 
Answer the user's question using ONLY the provided context.
 
If the answer is not available in the context, say:
 
"I could not find this information in the document."
 
Context:
{context}
 
Question:
{question}
 
Answer:
"""
 
    llm = get_llm()
    response = llm.invoke(prompt)
    return response.content
 
 
# --------------------------------------------------
# Session state
# --------------------------------------------------
 
if "messages" not in st.session_state:
    st.session_state.messages = []
 
# --------------------------------------------------
# Sidebar — document upload / knowledge base
# --------------------------------------------------
 
with st.sidebar:
    st.markdown("## 📄 RAG PDF Assistant")
    st.caption("Upload a PDF, then ask questions about it.")
 
    st.divider()
 
    st.markdown("### Upload document")
    uploaded_file = st.file_uploader("Choose a PDF file", type=["pdf"])
 
    if uploaded_file is not None:
        if st.button("Add to knowledge base", use_container_width=True, type="primary"):
            ingest_pdf(uploaded_file)
            st.rerun()
 
    st.divider()
 
    st.markdown("### Knowledge base status")
    if db_exists():
        st.success("Vector database ready")
    else:
        st.warning("No documents ingested yet")
 
    st.divider()
 
    if st.button("🗑️ Clear chat history", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
 
    st.caption(f"Embedding model: `{EMBED_MODEL}`")
    st.caption(f"LLM: `{LLM_MODEL}`")
 
# --------------------------------------------------
# Main chat area
# --------------------------------------------------
 
st.title("💬 Chat with your PDF")
 
if not db_exists():
    st.info("👈 Upload a PDF from the sidebar and click **Add to knowledge base** to get started.")
 
# Render chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
 
# Chat input
question = st.chat_input("Ask a question about your document...", disabled=not db_exists())
 
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)
 
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            answer = answer_question(question)
        st.markdown(answer)
 
    st.session_state.messages.append({"role": "assistant", "content": answer})