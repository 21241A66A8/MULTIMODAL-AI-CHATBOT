import streamlit as st
import os
import speech_recognition as sr
from pydantic import ConfigDict
from langchain_groq import ChatGroq
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain.chains import create_retrieval_chain
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import PyPDFDirectoryLoader
from dotenv import load_dotenv
import time
load_dotenv()

class CustomConfig:
    model_config = ConfigDict(arbitrary_types_allowed=True)

groq_api_key = os.getenv("GROQ_API_KEY")

if not groq_api_key:
    st.error("⚠ GROQ API key not found! Please check your .env file.")
    st.stop()

st.title("ChatGroq With Llama3 Demo (Voice Enabled)")

llm = ChatGroq(groq_api_key=groq_api_key, model_name="Llama3-8b-8192")

prompt = ChatPromptTemplate.from_template(
    """
    Answer the questions based on the provided context only.
    Please provide the most accurate response based on the question.
    <context>
    {context}
    <context>
    Questions: {input}
    """
)

def vector_embedding():
    if "vectors" not in st.session_state:
        try:
            st.session_state.embeddings = HuggingFaceEmbeddings()
            st.session_state.loader = PyPDFDirectoryLoader("./data")
            st.session_state.docs = st.session_state.loader.load()

            if not st.session_state.docs:
                st.error("⚠ No documents found in './data'. Please check the folder.")
                return

            st.session_state.text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
            st.session_state.final_documents = st.session_state.text_splitter.split_documents(st.session_state.docs[:20])

            if not st.session_state.final_documents:
                st.error("⚠ Document splitting failed. Please check the input files.")
                return

            texts = [doc.page_content for doc in st.session_state.final_documents]
            st.session_state.vectors = FAISS.from_texts(texts, st.session_state.embeddings)
            st.success(" Vector Store DB is Ready!")

        except Exception as e:
            st.error(f" Error during vector embedding: {e}")

def recognize_speech():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        st.info("🎤 Listening... Please speak now.")
        try:
            audio = recognizer.listen(source, timeout=5)
            text = recognizer.recognize_google(audio)
            return text
        except sr.UnknownValueError:
            st.error(" Could not understand the audio.")
        except sr.RequestError:
            st.error(" Speech Recognition service is unavailable.")
        except sr.WaitTimeoutError:
            st.error(" No speech detected. Try again.")
    return ""

if "user_query" not in st.session_state:
    st.session_state.user_query = ""

prompt1 = st.text_input("Enter Your Question From Documents", value=st.session_state.user_query)

if st.button("Use Voice Input 🎙️"):
    voice_text = recognize_speech()
    if voice_text:
        st.session_state.user_query = voice_text
        st.rerun()

if st.button("Embed Documents"):
    vector_embedding()

if prompt1 and "vectors" in st.session_state:
    document_chain = create_stuff_documents_chain(llm, prompt)
    retriever = st.session_state.vectors.as_retriever()
    retrieval_chain = create_retrieval_chain(retriever, document_chain)

    start = time.process_time()
    
    try:
        response = retrieval_chain.invoke({'input': prompt1})
        elapsed_time = time.process_time() - start

        st.write(f" Response Time: {elapsed_time:.2f} seconds")
        answer = response.get('answer', "⚠ No answer found.")
        st.write(answer)

        with st.expander(" Document Similarity Search"):
            for i, doc in enumerate(response.get("context", [])):
                st.write(doc.page_content)
                st.write("🔹" * 20)

    except Exception as e:
        st.error(f" Error during retrieval: {e}")
