# Agentic RAG with PDF Upload

A simple Retrieval-Augmented Generation (RAG) application that allows users to upload PDF documents and ask questions based on their content.

The application retrieves relevant information from the uploaded document and uses a Large Language Model (LLM) to generate answers.

## Features

- Upload PDF documents.
- Extract and process PDF text.
- Split documents into smaller chunks.
- Generate embeddings using Hugging Face.
- Store and search document embeddings using FAISS.
- Retrieve relevant content based on user questions.
- Generate answers using Groq LLM.
- Interactive chatbot interface using Gradio.

## Tech Stack

- **Language:** Python
- **LLM:** Groq
- **Framework:** LangChain
- **Vector Store:** FAISS
- **Embeddings:** Hugging Face
- **PDF Processing:** PyPDF
- **UI:** Gradio

## How It Works

1. Upload a PDF document.
2. Extract text from the document.
3. Split the extracted text into smaller chunks.
4. Generate vector embeddings for the chunks.
5. Store embeddings in FAISS.
6. Search for relevant chunks when a question is asked.
7. Pass the retrieved context to the Groq LLM.
8. Display the generated answer.

## Project Structure

```text
Agentic_RAG/
│
├── agent.py
├── app.py
├── config.py
├── rag.py
├── requirements.txt
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/NIKHITHA2006/Agentic-RAG-with-PDF-upload.git
cd Agentic-RAG-with-PDF-upload
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API key

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
MODEL=llama-3.3-70b-versatile
```

### 5. Run the application

```bash
python app.py
```

Open the Gradio URL displayed in the terminal.

## Deployment

The application is deployed using Hugging Face Spaces.

**Live Demo:** https://Nikhii-Agentic-RAG.hf.space

## Author

**Nikhitha Manivel**

GitHub: https://github.com/NIKHITHA2006

