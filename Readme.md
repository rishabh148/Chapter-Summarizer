# Chapter Summariser

A fast, Streamlit-based application that allows users to upload PDF chapters and generate instant, high-quality summaries. 

It leverages **Groq** (Llama 3) for lightning-fast text generation and the **Hugging Face Inference API** for free, cloud-based document embeddings, keeping the app lightweight and fast.

## Key Features

* **Instant Summarization:** Drag-and-drop UI to easily upload PDF chapters and get concise summaries.
* **High Performance:** Powered by Llama 3 via ChatGroq for rapid inference.
* **Zero Local Overhead:** Offloads heavy vector embeddings to the cloud using Hugging Face (`all-MiniLM-L6-v2`).

## Tech Stack

Streamlit | LangChain | Groq API (Llama 3) | Hugging Face | FAISS

## Quick Start

**1. Prerequisites**
* Python 3.8+
* Free API keys: [Groq](https://console.groq.com/) & [Hugging Face](https://huggingface.co/settings/tokens)

**2. Installation**
```bash
git clone [https://github.com/rishabh148/chapter-summariser.git](https://github.com/rishabh148/chapter-summariser.git)
cd chapter-summariser
```