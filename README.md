# 📧 AI Email Writer – Version 2

## 🚀 RAG-Based AI Email Assistant using LangChain & Google Gemini

A Retrieval-Augmented Generation (RAG) based AI Email Assistant that retrieves relevant email context from a local knowledge base and generates intelligent, context-aware responses using **Google Gemini** and **LangChain**.

This project demonstrates how Retrieval-Augmented Generation (RAG) enhances the accuracy of Large Language Models (LLMs) by retrieving relevant information before generating responses.

---

# 📌 Project Overview

Traditional LLMs generate responses based only on their pretrained knowledge. In contrast, this project uses **Retrieval-Augmented Generation (RAG)** to search a local email database, retrieve the most relevant email content, and provide it as context to Google Gemini for more accurate and relevant responses.

---

# 🎯 Objectives

- Build a Retrieval-Augmented Generation (RAG) application.
- Retrieve relevant emails from a local knowledge base.
- Generate context-aware AI responses.
- Integrate Google Gemini with LangChain.
- Demonstrate semantic search using vector embeddings.

---

# ✨ Features

- 🤖 Google Gemini LLM
- 📚 Retrieval-Augmented Generation (RAG)
- 🔍 Semantic Search
- 📧 Email Knowledge Base
- 🗂️ Chroma Vector Database
- ⚡ Streamlit Web Interface
- 🔗 LangChain Integration
- 📝 Markdown Response Generation

---

# 🛠️ Technology Stack

- Python
- Streamlit
- LangChain
- Google Gemini API
- Chroma Vector Database
- Google Generative AI Embeddings
- Python Dotenv

---

# 📂 Project Structure

```
Version-2
│
├── app.py
├── rag.py
├── requirements.txt
├── .env
├── README.md
│
├── emails
│   ├── email1.txt
│   ├── email2.txt
│   ├── email3.txt
│   ├── email4.txt
│   └── email5.txt
│
└── vector_store
```

---

# ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/reddyvennela-362/Version-2.git
```

### Navigate to the Project

```bash
cd Version-2
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Configure API Key

Create a `.env` file in the project root.

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

---

# ▶️ Run the Project

```bash
streamlit run app.py
```

The application will open in your browser.

```
http://localhost:8501
```

---

# 🔄 Project Workflow

```
User Query
     │
     ▼
Streamlit Interface
     │
     ▼
RAG Pipeline
     │
     ▼
Load Email Documents
     │
     ▼
Split Documents into Chunks
     │
     ▼
Generate Embeddings
     │
     ▼
Store in Chroma Vector Database
     │
     ▼
Retrieve Relevant Email Chunks
     │
     ▼
Google Gemini LLM
     │
     ▼
Generate AI Response
     │
     ▼
Display Response in Markdown
```

---

# 📚 How RAG Works

### Step 1
Load all email documents from the **emails/** folder.

### Step 2
Split documents into smaller chunks.

### Step 3
Generate embeddings using Google Generative AI Embeddings.

### Step 4
Store embeddings inside the Chroma Vector Database.

### Step 5
Accept a user query.

### Step 6
Retrieve the most relevant email chunks.

### Step 7
Pass the retrieved context to Google Gemini.

### Step 8
Generate an accurate and context-aware response.

---

# 📁 File Description

## app.py

- Streamlit frontend
- User interface
- Accepts user queries
- Displays generated responses

---

## rag.py

- Loads documents
- Creates embeddings
- Stores vectors
- Retrieves documents
- Sends retrieved context to Gemini
- Returns AI-generated responses

---

## emails/

Contains sample email documents used as the knowledge base.

Examples include:

- Leave Request
- Job Application
- Complaint Email
- Meeting Request
- Thank You Email

---

## vector_store/

Stores the Chroma vector database generated from the email dataset.

---

## requirements.txt

Contains all required Python libraries.

---

## .env

Stores the Google Gemini API Key securely.

---

# 📌 Example

### User Input

```
Write a professional reply to a client asking for the current project status.
```

### AI Output

```markdown
# Subject: Project Update

Dear Client,

Thank you for reaching out regarding the project status.

Our team has successfully completed the current development phase and is now conducting testing and quality assurance. We appreciate your patience and will continue to keep you informed about our progress.

Please feel free to contact us if you have any additional questions.

Best Regards,
Project Team
```

---

# 📦 Required Libraries

```
streamlit
langchain
langchain-community
langchain-google-genai
langchain-chroma
chromadb
google-generativeai
python-dotenv
sentence-transformers
tiktoken
```

---

# 🚀 Future Enhancements

- Gmail Integration
- AI Email Reply Generator
- Grammar Correction
- Email Summarization
- Email Templates
- Tone Selection
- Multi-language Support
- PDF Export
- Email Quality Analyzer
- AI Subject Line Generator

---

# 👩‍💻 Author

**Nagilla Laxmi Vennela**

B.Tech Final Year Project

AI Email Writer using Retrieval-Augmented Generation (RAG), LangChain, Google Gemini, and Streamlit.

---

# 📜 License

This project is developed for educational and research purposes.

---

# ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.
