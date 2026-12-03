from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader

embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

def process_pdf(file):
    text = ""

    try:
        reader = PdfReader(file)

        for page in reader.pages:
            try:
                extracted = page.extract_text()
                if extracted:
                    text += extracted + "\n"
            except:
                continue

        if not text.strip():
            raise ValueError("No readable text found in PDF")

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )

        chunks = splitter.split_text(text)

        if len(chunks) == 0:
            raise ValueError("No chunks created from PDF")

        db = FAISS.from_texts(chunks, embedding)
        return db

    except Exception as e:
        raise Exception(f"PDF processing failed: {str(e)}")


def retrieve(db, query, k=3):
    docs = db.similarity_search(query, k=k)
    return [doc.page_content for doc in docs]