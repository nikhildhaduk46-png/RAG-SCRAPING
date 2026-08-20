# RAG-SCRAPING

A Python-based **Retrieval-Augmented Generation (RAG)** project that scrapes website content, converts the extracted content into documents, creates embeddings, stores them in a vector database, and uses an LLM to answer questions based on the retrieved information.

## 🚀 Features

* Web scraping using Python
* Website text extraction
* HTML content processing with BeautifulSoup
* Document creation and processing
* Text splitting into smaller chunks
* Embedding generation
* Vector storage using ChromaDB
* Retrieval-Augmented Generation (RAG)
* LLM-based question answering
* Environment variable support using `.env`
* Python virtual environment support

## 🏗️ Project Structure

```text
RAG-SCRAPING/
│
├── .gitignore
├── README.md
├── requirements.txt
│
├── app.py
├── ingest.py
├── scraper.py
│
├── data/
│   └── scraped documents
│
├── documents/
│   └── source documents
│
└── src/
    └── project source code
```

> **Note:** The exact files and folders may vary depending on your implementation.

## 🛠️ Technologies Used

* Python
* BeautifulSoup
* Requests
* LangChain
* ChromaDB
* Hugging Face / Embeddings
* Groq / LLM
* ReportLab
* Git
* GitHub

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/nikhildhaduk46-png/RAG-SCRAPING.git
```

### 2. Open the project directory

```bash
cd RAG-SCRAPING
```

### 3. Create a virtual environment

Windows:

```powershell
python -m venv venv
```

### 4. Activate the virtual environment

```powershell
venv\Scripts\activate
```

### 5. Install dependencies

```powershell
pip install -r requirements.txt
```

## 🔐 Environment Variables

Create a `.env` file in the project root:

```text
GROQ_API_KEY=your_groq_api_key
```

If your project uses additional APIs, add them to `.env` as required.

**Never upload the `.env` file to GitHub.**

Example:

```text
.env
```

should be included in `.gitignore`.

## 📄 Example `.gitignore`

```text
venv/
.env
__pycache__/
*.pyc
chroma_db/
*.log
.vscode/
.idea/
```

## 🕷️ Web Scraping

The scraping component collects text content from the target website and processes the HTML content.

Typical flow:

```text
Website
   ↓
HTTP Request / Browser
   ↓
HTML Content
   ↓
BeautifulSoup
   ↓
Clean Text
   ↓
Document
```

The extracted content can then be saved locally for further processing.

## 🧩 RAG Pipeline

The project follows this general RAG pipeline:

```text
Website / Documents
        ↓
     Scraping
        ↓
   Text Extraction
        ↓
   Text Cleaning
        ↓
   Text Splitting
        ↓
     Embeddings
        ↓
     ChromaDB
        ↓
   Similarity Search
        ↓
   Relevant Documents
        ↓
        LLM
        ↓
     Final Answer
```

## 📥 Document Ingestion

The ingestion process reads the scraped documents and prepares them for vector storage.

Example:

```bash
python ingest.py
```

The ingestion process generally performs:

1. Load documents
2. Clean documents
3. Split documents into chunks
4. Generate embeddings
5. Store embeddings in ChromaDB

## 💬 Question Answering

After the documents have been indexed, the application can retrieve relevant information from ChromaDB and provide it to the LLM as context.

Example:

```text
User Question
      ↓
Question Embedding
      ↓
ChromaDB Similarity Search
      ↓
Relevant Chunks
      ↓
LLM
      ↓
Answer
```

## ▶️ Run the Application

Activate your virtual environment:

```powershell
venv\Scripts\activate
```

Then run the application according to your entry file.

For example:

```powershell
python app.py
```

If your application uses Streamlit:

```powershell
streamlit run app.py
```

## 📦 Dependencies

All required Python packages should be listed in:

```text
requirements.txt
```

To install them:

```powershell
pip install -r requirements.txt
```

To generate the file from your local environment:

```powershell
pip freeze > requirements.txt
```

## 🔒 Security

This project uses environment variables for API credentials.

### Do NOT upload:

```text
.env
venv/
API keys
Passwords
Database credentials
Private tokens
```

Only upload the source code and required project files.

## 📌 Git Commands

Initialize the repository:

```bash
git init
```

Create the main branch:

```bash
git branch -M main
```

Add the GitHub remote:

```bash
git remote add origin https://github.com/nikhildhaduk46-png/RAG-SCRAPING.git
```

Add project files:

```bash
git add .
```

Commit:

```bash
git commit -m "Initial RAG scraping project"
```

Push:

```bash
git push -u origin main
```

## 👨‍💻 Author

**Nikhil Dhaduk**

GitHub: https://github.com/nikhildhaduk46-png

## 📜 License

This project is intended for educational and development purposes.
