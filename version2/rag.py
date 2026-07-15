import os
from dotenv import load_dotenv

from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter

from langchain_google_genai import (
    GoogleGenerativeAIEmbeddings,
    ChatGoogleGenerativeAI,
)

from langchain_chroma import Chroma
from langchain.chains import RetrievalQA

# ----------------------------
# Load API Key
# ----------------------------

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# ----------------------------
# Embedding Model
# ----------------------------

embeddings = GoogleGenerativeAIEmbeddings(
    model="models/embedding-001",
    google_api_key=GOOGLE_API_KEY
)

# ----------------------------
# LLM
# ----------------------------

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.3,
    google_api_key=GOOGLE_API_KEY
)

# ----------------------------
# Load Email Dataset
# ----------------------------

loader = DirectoryLoader(
    "emails",
    glob="*.txt",
    loader_cls=TextLoader
)

documents = loader.load()

# ----------------------------
# Split Documents
# ----------------------------

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

docs = splitter.split_documents(documents)

# ----------------------------
# Create Vector Database
# ----------------------------

vector_db = Chroma.from_documents(
    documents=docs,
    embedding=embeddings,
    persist_directory="vector_store"
)

retriever = vector_db.as_retriever(
    search_kwargs={"k": 3}
)

# ----------------------------
# Retrieval QA Chain
# ----------------------------

qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=retriever
)

# ----------------------------
# Function
# ----------------------------

def ask_ai(question):

    response = qa_chain.invoke(
        {"query": question}
    )

    return response["result"]