📄 RAG-Powered Intelligent Document Research Engine

A Generative AI-based system that enables accurate, source-backed question answering over private unstructured documents using a Retrieval-Augmented Generation (RAG) pipeline.

🚀 Overview

This project bridges the gap between static pre-trained LLMs and dynamic user data by retrieving relevant document context before generating answers.
It ensures high factual accuracy and significantly reduces LLM hallucinations.

🧠 Key Features
🔍 Semantic Search over documents using vector embeddings
📚 Source-Cited Answers for better explainability
⚡ Low Latency Retrieval using vector database
🎯 Reduced Hallucination with context-grounded responses
💻 Interactive UI for real-time querying
📄 Supports PDF-based document ingestion
🏗️ System Architecture
User Query
   ↓
Embedding Generation
   ↓
Vector Search (ChromaDB)
   ↓
Top-K Relevant Chunks
   ↓
LLM (Context + Query)
   ↓
Final Answer + Sources
🛠️ Tech Stack
Language: Python
LLM Framework: LangChain
Embeddings: OpenAI
Vector Database: ChromaDB
Frontend: Streamlit
📂 Project Structure
rag-document-research-engine/
│── app.py              # Streamlit UI
│── ingest.py           # Document processing & embedding
│── rag_pipeline.py     # RAG logic
│── requirements.txt
│── .env
│── data/               # Input documents
│── db/                 # Vector database
⚙️ Setup Instructions
1️⃣ Clone Repository
git clone https://github.com/your-username/rag-document-research-engine.git
cd rag-document-research-engine
2️⃣ Install Dependencies
pip install -r requirements.txt
3️⃣ Add API Key

Create .env file:

OPENAI_API_KEY=your_api_key_here
4️⃣ Add Documents

Place your PDF files inside:

data/
5️⃣ Create Vector Database
python ingest.py
6️⃣ Run Application
streamlit run app.py 
