import os
import streamlit as st
from dotenv import load_dotenv
from utils import load_pdf, build_vectorstore
from langchain_groq import ChatGroq

load_dotenv()

st.set_page_config(page_title="RAG Demo", page_icon="✨")

st.title("RAG Demo App")
st.write("Upload a PDF, then ask questions about it!")

GROQ_API_KEY = os.getenv("GROQ_API_KEY")


uploaded_file = st.file_uploader("Upload a PDF", type=["pdf"])

if uploaded_file:
    st.success("File uploaded successfully!")

    docs = load_pdf(uploaded_file)
    vectordb = build_vectorstore(docs)

    retriever = vectordb.as_retriever()

    query = st.text_input("Ask a question about the document:")
    if query:
        if not GROQ_API_KEY:
            st.error("Set the GROQ_API_KEY environment variable before asking a question.")
            st.stop()

        llm = ChatGroq(
            model="openai/gpt-oss-120b",
            groq_api_key=GROQ_API_KEY,
        )

        with st.spinner("Thinking..."):
            documents = retriever.invoke(query)
            context = "\n\n".join(document.page_content for document in documents)
            prompt = (
                "Answer the question using only the supplied context. "
                # "If the answer is not in the context, say you do not know.\n\n"
                f"Context:\n{context}\n\nQuestion: {query}"
            )
            print(f"LOG:{context}")
            answer = llm.invoke(prompt).content
        st.write("### 📌 Answer:")
        st.write(answer)
