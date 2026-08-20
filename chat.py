import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma



load_dotenv()


# --------------------------------------------------
# 1. Load embeddings
# --------------------------------------------------

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# --------------------------------------------------
# 2. Load Chroma database
# --------------------------------------------------

vectorstore = Chroma(
    persist_directory="./chroma_db",
    embedding_function=embeddings
)


# --------------------------------------------------
# 3. Create retriever
# --------------------------------------------------

retriever = vectorstore.as_retriever(
    search_kwargs={"k": 4}
)


# --------------------------------------------------
# 4. Create Groq LLM
# --------------------------------------------------

llm = ChatGroq(
    model="qwen/qwen3.6-27b",
    temperature=0
)


# --------------------------------------------------
# 5. Ask question
# --------------------------------------------------

while True:

    question = input("\nYou: ")

    if question.lower() in ["exit", "quit", "bye"]:
        print("Goodbye!")
        break

    # Retrieve relevant documents
    docs = retriever.invoke(question)

    # Combine retrieved text
    context = "\n\n".join(
        doc.page_content for doc in docs
    )

    # Prompt
    prompt = f"""
You are a document-based question answering assistant.

Answer the user's question using ONLY the provided context.

If the answer is not available in the context,
say:

"I could not find this information in the document."

Context:
{context}

Question:
{question}

Answer:
"""

    # Ask Groq
    response = llm.invoke(prompt)

    print("\nAssistant:")
    print(response.content)