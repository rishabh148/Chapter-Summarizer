# Bring-Your-Own-PDF Q&A Chatbot (Llama 3 & Hugging Face)

A fully free-to-run, Streamlit-based Retrieval-Augmented Generation (RAG) application. This app allows users to upload their own PDF documents through the UI and chat with them instantly. 

It leverages **Groq** for lightning-fast inference using the **Llama 3** model, and offloads the heavy lifting of document embeddings to the cloud using the free **Hugging Face Inference API**—meaning it runs smoothly without draining your local machine's resources.

## Features

* **Bring Your Own Data:** An intuitive drag-and-drop UI to upload multiple PDF documents directly in the browser.
* **100% Free Cloud Embeddings:** Uses the Hugging Face Inference API (`all-MiniLM-L6-v2`) to generate document vectors in the cloud at zero cost.
* **Lightning-Fast Inference:** Powered by ChatGroq (`llama-3.1-8b-instant`) for incredibly fast and accurate conversational responses.
* **Smart Text Chunking:** Uses LangChain's `RecursiveCharacterTextSplitter` to break down large PDFs into digestible context windows.
* **Source Transparency:** Includes an expandable section that displays the exact document chunks used to generate the LLM's answer.

## Tech Stack

* **Frontend:** Streamlit
* **Framework:** LangChain
* **LLM:** Llama 3 (via Groq API)
* **Embeddings:** Hugging Face Inference API
* **Vector Database:** FAISS

## Prerequisites

Before running this application, ensure you have the following:

* Python 3.8 or higher
* A free [Groq API Key](https://console.groq.com/)
* A free [Hugging Face Access Token](https://huggingface.co/settings/tokens) (Read access is sufficient)

## Installation

**1. Clone the repository**
```bash
git clone [https://github.com/rishabh148/bring-your-own-pdf.git](https://github.com/rishabh148/bring-your-own-pdf.git)
cd bring-your-own-pdf.git