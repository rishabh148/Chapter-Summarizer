import streamlit as st
import os
import tempfile
from dotenv import load_dotenv

# --- Core & Chains ---
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_classic.chains import create_retrieval_chain

# --- Specialized Partner Packages ---
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEndpointEmbeddings

load_dotenv()

## Load API Keys
groq_api_key = os.getenv('GROQ_API_KEY')
hf_token = os.getenv('HF_TOKEN') # Added Hugging Face Token

st.title("Chapter Summariser")

llm = ChatGroq(groq_api_key=groq_api_key,
             model_name="llama-3.1-8b-instant")

prompt = ChatPromptTemplate.from_template(
"""
You are an expert summarizer. Based on the provided context from the document, provide a comprehensive, well-structured summary of the requested chapter or section. 

Guidelines:
- Highlight the main arguments, key concepts, and critical definitions.
- Use bullet points for readability.
- If the provided context does not cover the requested chapter, state that the chapter could not be found.

<context>
{context}
<context>
Chapter/Section to Summarize: {input}
"""
)

def vector_embedding(uploaded_files):
    if "vectors" not in st.session_state:
        # 1. Initialize Hugging Face Inference API (Modern LangChain structure)
        st.session_state.embeddings = HuggingFaceEndpointEmbeddings(
            model="sentence-transformers/all-MiniLM-L6-v2",
            huggingfacehub_api_token=hf_token
        )
        st.session_state.docs = []
        
        # 2. Process each uploaded file
        for uploaded_file in uploaded_files:
            with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_file:
                temp_file.write(uploaded_file.getvalue())
                temp_file_path = temp_file.name
            
            loader = PyPDFLoader(temp_file_path)
            st.session_state.docs.extend(loader.load())
            os.remove(temp_file_path)

        # 3. Split and Embed
        st.session_state.text_splitter = RecursiveCharacterTextSplitter(chunk_size=4000, chunk_overlap=400)
        st.session_state.final_documents = st.session_state.text_splitter.split_documents(st.session_state.docs)
        st.session_state.vectors = FAISS.from_documents(st.session_state.final_documents, st.session_state.embeddings)

# --- UI FOR FILE UPLOAD ---
uploaded_files = st.file_uploader("Upload your PDF documents", type="pdf", accept_multiple_files=True)

if uploaded_files:
    if st.button("Process Documents"):
        if not hf_token:
            st.error("Please add your HF_TOKEN to the .env file to process documents.")
        else:
            with st.spinner("Processing and embedding documents via API..."):
                vector_embedding(uploaded_files)
                st.success("Vector Store DB Is Ready! You can now ask questions.")

prompt1 = st.text_input("Enter the Chapter Name or Topic you want to summarize (e.g., 'Summarize Chapter 2' or 'Summarize the section on Neural Networks')")

import time

if prompt1:
    if "vectors" in st.session_state:
        document_chain = create_stuff_documents_chain(llm, prompt)
        retriever = st.session_state.vectors.as_retriever()
        retrieval_chain = create_retrieval_chain(retriever, document_chain)
        
        start = time.process_time()
        response = retrieval_chain.invoke({'input': prompt1})
        print("Response time :", time.process_time() - start)
        st.write(response['answer'])

        with st.expander("Document Similarity Search"):
            for i, doc in enumerate(response["context"]):
                st.write(doc.page_content)
                st.write("--------------------------------")
    else:
        st.warning("Please upload and process documents first.")