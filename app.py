import streamlit as st
from rag_pipeline import get_qa_chain

st.set_page_config(page_title="RAG Document Engine")

st.title("📄 RAG-Powered Document Research Engine")

qa_chain = get_qa_chain()

query = st.text_input("Ask your question:")

if query:
    with st.spinner("Searching documents..."):
        response = qa_chain(query)

        st.subheader("Answer")
        st.write(response["result"])

        st.subheader("Sources")
        for doc in response["source_documents"]:
            st.write(doc.metadata.get("source", "Unknown"))