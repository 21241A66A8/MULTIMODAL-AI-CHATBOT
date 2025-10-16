# Voice-Enabled AI Chatbot with Document and Web Knowledge Integration

This project is a voice-enabled AI chatbot powered by Groq's LLaMA3 model that allows users to query information from PDF documents and dynamically scraped web content. Using speech recognition and natural language understanding, users can interact with the chatbot through voice or text to ask questions based on their uploaded documents. The system utilizes LangChain for prompt management and vector-based document retrieval using FAISS, while also featuring a web scraper that extracts structured content from any given URL and saves it in Markdown, DOCX, or PDF format. The solution is built with Streamlit for a responsive, interactive UI and is ideal for use cases like automated document assistants, research helpers, and policy information bots.

## 📁 Project Structure

📁 Code/
├── 📁 data/
│ └── 📄 scraped_content.pdf # PDF file containing content scraped from a website.
├── 📄 .env # Environment file storing info like the GROQ API key.
├── 📄 app.py # Streamlit app that enables voice,text-based queries.
├── 📄 requirements.txt # Lists all required Python packages to set up project
├── 📄 scraping.py # Script to scrape website & save as PDF, DOCX,Markdown.
└── 📄 Readme.md # file explaining setup, usage, and structure.

### 🚀 Features

**🧠 LLM-Powered Q\&A**
Uses Groq's LLaMA3 model to answer questions based on the context extracted from PDF documents.
**🎤 Voice Input Support**
Allows users to ask questions using voice commands with integrated speech recognition.
**📄 PDF Document Processing**
Uploads and processes PDF files for contextual information retrieval using embeddings and vector search.
**🌐 Website Scraping**
Scrapes content from any website and converts it into a readable document format (PDF, DOCX, or Markdown).
**🔍 Context-Aware Responses**
Retrieves relevant document chunks using FAISS and LangChain for highly accurate and contextual answers.
**🖥️ Streamlit Web Interface**
Provides a simple and interactive UI to embed documents, ask questions, and view relevant source text.

## 🧰 Requirements

**Install the required libraries**
pip install streamlit langchain langchain-community
pip install langchain-core langchain-groq huggingface-hub
pip install sentence-transformers faiss-cpu python-dotenv

## 🚀 How to Run

1. Install required libraries
2. Create a .env file in the project root and add your Groq API key:
3. To scrape website content into PDF, Markdown, or DOCX:
   python scraping.py
4. Input the URL for which scraping is to be done.
5. Move the scraped file into data folder fo further process.
6. Run the Streamlit app:
   streamlit run app.py
7. In the interface ask the text based query or using voice commands.
8. Click on Embedded document for the result.

## 📦 Future Improvements

1. Add support for multiple document formats like DOCX and TXT.
2. Implement real-time streaming of chatbot responses for faster interaction.
3. Integrate user authentication to save and personalize chat history.
4. Enhance error handling with detailed logging and graceful fallbacks.
