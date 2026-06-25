import streamlit as st
from bedrock_client import ask_knowledge_base
from config import AWS_REGION, KNOWLEDGE_BASE_ID, MODEL_ID

st.set_page_config(
    page_title="AWS Bedrock RAG",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AWS Bedrock RAG Assistant")
st.caption("Powered by Amazon Bedrock Knowledge Base")

with st.sidebar:
    st.header("Application Details")
    st.write(f"**Region:** {AWS_REGION}")
    st.write(f"**Knowledge Base:** {KNOWLEDGE_BASE_ID}")
    st.write(f"**Model:** {MODEL_ID}")

prompt = st.chat_input("Ask a question to the knowledge base:")

if prompt:

    with st.chat_message("user"):
        st.write(f":blue[You : {prompt}]")

    with st.chat_message("assistant"):
        with st.spinner("Searching Knowledge Base..."):
            try:
                response = ask_knowledge_base(prompt)
            except Exception as e:
                st.error(f"Error: {str(e)}")

        st.markdown(response)