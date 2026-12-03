# Agentic RAG with PDF Upload

An intelligent **Retrieval-Augmented Generation (RAG)** application that allows users to upload PDF documents and ask questions about their content using Large Language Models (LLMs).

The system retrieves relevant information from uploaded documents and generates context-aware answers, making document analysis faster and more efficient.

## Features

- **PDF Upload:** Upload PDF documents and interact with their content.
- **Intelligent Question Answering:** Ask natural-language questions about uploaded documents.
- **Retrieval-Augmented Generation:** Retrieves relevant document information before generating answers.
- **LLM Integration:** Uses Groq-powered language models for response generation.
- **Vector Search:** Finds relevant document content using semantic similarity.
- **Interactive Interface:** Simple and user-friendly interface built with Gradio.
- **Context-Aware Responses:** Generates answers based on retrieved document information.

## Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| LLM Provider | Groq |
| Framework | LangChain |
| Vector Database | FAISS |
| Interface | Gradio |
| Document Processing | PyPDF |
| Environment Management | Python dotenv |
| Deployment | Hugging Face Spaces |

## Architecture

1. **Document Upload:** The user uploads a PDF document.
2. **Text Extraction:** Text is extracted from the uploaded PDF.
3. **Text Processing:** Extracted content is divided into smaller chunks.
4. **Embedding Generation:** Text chunks are converted into vector embeddings.
5. **Vector Storage:** Embeddings are stored in FAISS for efficient similarity search.
6. **Retrieval:** Relevant chunks are retrieved based on the user's question.
7. **Answer Generation:** The retrieved context is passed to the LLM through Groq to generate a relevant answer.
8. **Response Display:** The generated answer is displayed through the Gradio interface.

## Project Structure

```text
Agentic-RAG-with-PDF-upload/
│
├── agent.py
├── app.py
├── config.py
├── rag.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/NIKHITHA2006/Agentic-RAG-with-PDF-upload.git
cd Agentic-RAG-with-PDF-upload
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root directory.

```env
GROQ_API_KEY=your_groq_api_key
MODEL=llama-3.3-70b-versatile
```

Never upload your `.env` file or expose your API key publicly.

### 5. Run the application

```bash
python app.py
```

Open the local Gradio URL displayed in your terminal.

## Environment Variables

| Variable | Description |
|---|---|
| `GROQ_API_KEY` | API key used to access Groq models |
| `MODEL` | Groq model name used for response generation |

## Future Enhancements

- Support for multiple PDF uploads.
- Improved document retrieval and reranking.
- Conversation memory for multi-turn interactions.
- Advanced agent-based retrieval workflows.
- Document summarization and comparison.

## Author

**Nikhitha Manivel**

GitHub: [NIKHITHA2006](https://github.com/NIKHITHA2006)

---

If you find this project useful, consider giving the repository a ⭐.

