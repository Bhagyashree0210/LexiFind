
# ⚖️ LexiFind — AI-Powered Legal Document Intelligence

### Intelligence meets law.

LexiFind is an AI-powered legal document intelligence platform designed to simplify document management, intelligent information retrieval, and legal research using Retrieval-Augmented Generation (RAG).

The platform combines document processing, cloud database storage, full-text search, and local large language model inference into a unified LegalTech workspace.

---

## 🚀 Key Features

- **Intelligent PDF Processing** — Extract text, page-level content, and document metadata from PDF files.
- **Permanent Document Library** — Store and retrieve previously processed documents using MongoDB Atlas.
- **Smart Search** — Perform full-text keyword searches across indexed documents using Elasticsearch.
- **Fuzzy Search** — Retrieve relevant results even when search queries contain spelling errors.
- **AI Legal Assistant** — Ask natural language questions about uploaded documents.
- **Retrieval-Augmented Generation (RAG)** — Generate answers using relevant retrieved document context.
- **Source References** — View supporting document names and page numbers.
- **Duplicate Detection** — Prevent repeated uploads using file hashing.
- **Analytics Dashboard** — Monitor document counts, total pages, and extracted words.
- **Premium LegalTech Interface** — Integrated research workspace with a professional navy, white, and gold theme.
- **Local LLM Inference** — Generate AI responses using Ollama without requiring a paid LLM API.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Frontend and user interface |
| FastAPI | REST API and backend services |
| MongoDB Atlas | Cloud document storage |
| Elasticsearch | Full-text search and information retrieval |
| Docker | Search engine containerization |
| PyMuPDF | PDF text extraction |
| Ollama | Local LLM execution |
| Llama 3.2 (1B) | AI response generation |
| SHA-256 | Duplicate document detection |
| Git & GitHub | Version control |

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Frontend]
    B --> C[FastAPI Backend]

    C --> D[PDF Processing Service]
    D --> E[PyMuPDF Text Extraction]
    E --> F[(MongoDB Atlas)]
    E --> G[Elasticsearch]

    C --> F
    C --> G
    C --> H[RAG Service]

    H --> G
    G -->|Relevant Document Context| H
    H --> I[Ollama]
    I --> J[Llama 3.2]
    J --> H
    H -->|Answer and Source References| C

    C --> B

    subgraph Docker Container
        G
    end

    style A fill:#14243b,color:#ffffff
    style B fill:#203c5c,color:#ffffff
    style C fill:#14243b,color:#ffffff
    style F fill:#00684a,color:#ffffff
    style G fill:#b89a55,color:#ffffff
    style H fill:#203c5c,color:#ffffff
    style J fill:#14243b,color:#ffffff
```

---

## 🧠 RAG Workflow

LexiFind uses Retrieval-Augmented Generation to provide document-grounded AI responses.

```mermaid
flowchart LR
    A[User Question] --> B[Elasticsearch Retrieval]
    B --> C[Relevant Document Pages]
    C --> D[Context Construction]
    D --> E[Llama 3.2 via Ollama]
    E --> F[Generated Answer]
    F --> G[Document References]
```

### How it works

1. The user submits a natural language question.
2. Elasticsearch retrieves relevant document pages.
3. Retrieved text is combined with the user's question.
4. The prompt is passed to Llama 3.2 through Ollama.
5. The model generates an answer using the supplied context.
6. The interface displays the answer alongside document references.

The current implementation uses lexical information retrieval rather than vector embeddings.

---

## 📊 Application Modules

### 1. Dashboard

- Document processing statistics
- PDF upload and ingestion
- Extracted text preview
- Navigation to research tools

### 2. Document Explorer

- Permanent document library
- Document metadata
- Filename-based filtering
- Page-by-page text exploration

### 3. Smart Search

- Elasticsearch-powered full-text search
- Fuzzy keyword matching
- Highlighted search results
- Relevance scores
- Document and page references

### 4. AI Assistant

- Natural language document queries
- Context-based answer generation
- Local LLM inference
- Supporting document references
- Response time tracking
- Conversation interface

---

## 📂 Project Structure

```text
LexiFind/
│
├── .streamlit/
│   └── config.toml
│
├── services/
│   ├── init.py
│   ├── pdf_processor.py
│   ├── mongodb_service.py
│   ├── elasticsearch_service.py
│   └── rag_service.py
│
├── app.py
├── main.py
├── config.py
├── sync_documents.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.12
- Git
- Docker Desktop
- MongoDB Atlas account
- Ollama

### 1. Clone the repository

```bash
git clone https://github.com/Bhagyashree0210/LexiFind.git
cd LexiFind
```

### 2. Create a virtual environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root.

```env
MONGODB_HOST=your_mongodb_cluster_uri
MONGODB_USERNAME=your_database_username
MONGODB_PASSWORD=your_database_password
DATABASE_NAME=lexifind
```

Configure MongoDB Atlas network access to allow your current IP address.

Never commit your `.env` file or database credentials to GitHub.

### 5. Start Elasticsearch

Open Docker Desktop and execute:

```powershell
docker pull docker.elastic.co/elasticsearch/elasticsearch:8.17.0
```

```powershell
docker run -d --name lexifind-elasticsearch -p 127.0.0.1:9200:9200 -e "discovery.type=single-node" -e "xpack.security.enabled=false" -e "ES_JAVA_OPTS=-Xms512m -Xmx512m" -v lexifind-es-data:/usr/share/elasticsearch/data docker.elastic.co/elasticsearch/elasticsearch:8.17.0
```

For subsequent sessions, start the existing container:

```powershell
docker start lexifind-elasticsearch
```

This Elasticsearch configuration is intended for local development only.

### 6. Install the AI model

Download Ollama from:

https://ollama.com/download

Pull the model:

```bash
ollama pull llama3.2:1b
```

Ensure Ollama is running before using the AI Assistant.

### 7. Start the backend

Open a terminal and activate the virtual environment.

```powershell
.\venv\Scripts\Activate.ps1
python -m uvicorn main:app --reload
```

Backend:

http://127.0.0.1:8000

API Documentation:

http://127.0.0.1:8000/docs

### 8. Start the frontend

Open a separate terminal.

```powershell
.\venv\Scripts\Activate.ps1
python -m streamlit run app.py
```

Application:

http://localhost:8501

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Backend availability |
| GET | `/health` | System connection status |
| POST | `/upload` | Upload and process PDF |
| GET | `/documents` | Retrieve stored documents |
| GET | `/documents/{document_id}` | Retrieve a specific document |
| GET | `/search?q=keyword` | Search indexed documents |
| POST | `/ask` | Generate document-grounded AI answers |

---

## ⚖️ Example Use Cases

LexiFind can assist with information retrieval from:

- Employment agreements
- Rental agreements
- Non-disclosure agreements
- Business contracts
- Corporate policies
- Legal research documents

### Example Questions

- What is the monthly rent in the rental agreement?
- What is the employee's monthly salary?
- What is the required notice period?
- What confidentiality obligations are mentioned?
- What are the important contractual terms?

---

## 🧪 Functionality Testing

The application was manually tested using sample documents for:

- PDF text extraction
- Database storage and retrieval
- Duplicate document detection
- Keyword and fuzzy search
- Empty search results
- AI question answering
- Document source references
- Unrelated question handling
- Frontend and backend integration

---

## 📸 Application Screenshots

### 1. Dashboard
A centralized LegalTech workspace displaying document analytics, PDF ingestion, and research tools.

![LexiFind Dashboard](dashboard.png)

### 2. Document Explorer
A permanent document library with metadata, filename filtering, and document exploration.

![Document Explorer](document_explorer.png)

### 3. Smart Document Search
Elasticsearch-powered information retrieval with relevance scoring, fuzzy matching, and search performance metrics.

![Smart Document Search](smart_search.png)

### 4. AI Legal Assistant
RAG-powered question answering using Llama 3.2, with supporting document references and response time tracking.

![AI Legal Assistant](ai_assistant.png)


---

## 🔮 Future Enhancements

- Semantic search using vector embeddings
- Hybrid lexical and semantic retrieval
- OCR for scanned legal documents
- Automated legal clause extraction
- Contract comparison and risk identification
- User authentication and role-based access control
- Advanced document classification
- Cloud deployment
- Automated testing and CI/CD
- Improved retrieval and generation evaluation

---

## 🔒 Security and Limitations

- Database credentials are managed through environment variables.
- Sensitive configuration files are excluded from version control.
- LLM inference is performed locally using Ollama.
- Document storage uses MongoDB Atlas.
- The current system is a development prototype, not a production-ready legal platform.
- Scanned PDFs without selectable text require additional OCR support.
- AI-generated responses may contain inaccuracies and should be verified against original documents.

LexiFind does not provide professional legal advice.

---

## 👩‍💻 Developer

**Bhagyashree Patil**

B.Tech — Artificial Intelligence and Data Science  
NMIMS, Navi Mumbai

GitHub: [Bhagyashree0210](https://github.com/Bhagyashree0210)

---

**LexiFind — Bridging Artificial Intelligence and Legal Document Intelligence.**
