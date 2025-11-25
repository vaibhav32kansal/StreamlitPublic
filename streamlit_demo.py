
from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI
from langchain_core.globals import set_debug

#set_debug(True)


import streamlit as st
st.title("Ask LLM model Anything")

with st.sidebar:
    st.title("Provide your API Key")
    OPENAI_API_KEY = st.text_input("OPENAI_API_KEY", type="password")
if not OPENAI_API_KEY:
    st.info("Please enter your OpenAI API key to continue")
    st.stop()

llm=ChatOpenAI(model="gpt-5",api_key=OPENAI_API_KEY)
#llm=ChatOllama(model="llama3.2")

question = st.text_input("enter the question:")

if question:
    response=llm.invoke(question)
    st.write(response.content)