from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
# from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader

CHILD_CHUNK_SIZE = 120
CHILD_CHUNK_OVERLAP = 20

# Hierarchical (parent–child) chunking
def load_pdf(file) -> list[Document]:
    reader = PdfReader(file)
    documents = []

    for page_number, page in enumerate(reader.pages, start=1):
        page_text = (page.extract_text() or "").strip()
        if not page_text:
            continue

        # A page is the parent context; children are indexed independently.
        words = page_text.split()
        step = CHILD_CHUNK_SIZE - CHILD_CHUNK_OVERLAP
        for start in range(0, len(words), step):
            child_text = " ".join(words[start:start + CHILD_CHUNK_SIZE])
            if child_text:
                documents.append(
                    Document(
                        page_content=child_text,
                        metadata={
                            "source": getattr(file, "name", "uploaded.pdf"),
                            "page": page_number,
                            "parent_id": f"page-{page_number}",
                            "chunk_index": start // step,
                        },
                    )
                )

    return documents


def build_vectorstore(docs: list[Document]) -> Chroma:
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vectordb = Chroma.from_documents(docs, embeddings, persist_directory="./chroma_db")
    return vectordb
