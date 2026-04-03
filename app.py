import os

import streamlit as st
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq


load_dotenv()

# LangSmith tracking (optional)
os.environ["LANGCHAIN_TRACING_V2"] = os.getenv("LANGCHAIN_TRACING_V2", "true")
if os.getenv("LANGCHAIN_API_KEY"):
	os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")


prompt = ChatPromptTemplate.from_messages(
	[
		("system", "You are a helpful assistant. Please respond to user queries clearly."),
		("user", "Question: {question}"),
	]
)


st.title("LangChain Demo With Groq API")
input_text = st.text_input("Search the topic you want")

groq_api_key = os.getenv("GROQ_API_KEY")

if not groq_api_key:
	st.error("GROQ_API_KEY is missing in .env")
	st.stop()


llm = ChatGroq(model="llama-3.1-8b-instant", api_key=groq_api_key)
output_parser = StrOutputParser()
chain = prompt | llm | output_parser

if input_text:
	st.write(chain.invoke({"question": input_text}))
