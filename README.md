# 🤖 LangSmith Chatbot (LLM Wrapper-Based)

A lightweight chatbot built using **LangChain wrappers** with **LangSmith observability**, providing direct responses from an LLM without retrieval (RAG). This project focuses on **LLM tracing, debugging, and monitoring** in a production-style setup.

---

## 🚀 One-Line Description

**LangChain + LangSmith + Groq + Streamlit = Observable LLM Chatbot with tracing & debugging**

---

## 📌 Features

* 💬 Direct LLM responses (no RAG)
* 🔗 LangChain wrapper-based architecture
* 📊 LangSmith tracing & observability
* 🧠 Prompt templating using structured messages
* 💻 Interactive UI with Streamlit
* ⚡ Fast inference using Groq API
* 📝 Chat history management

---

## 🏗️ Architecture

```
User Input (Streamlit UI)
        ↓
LangChain Prompt Template
        ↓
LLM Wrapper (ChatGroq)
        ↓
Groq API (LLM Response)
        ↓
LangSmith (Tracing & Logs)
        ↓
Response Displayed in UI
```

---

## 🛠️ Tech Stack

* **Frontend:** Streamlit
* **LLM Framework:** LangChain
* **Observability:** LangSmith
* **LLM Provider:** Groq
* **Language:** Python

---

## 📁 Project Structure

```
langsmith-chatbot/
│
├── app.py              # Streamlit UI
├── llm.py              # LLM wrapper logic
├── prompt.py           # Prompt templates
├── config.py           # Environment setup
├── .env                # API keys (not pushed to Git)
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone <your-repo-url>
cd langsmith-chatbot
```

### 2. Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔐 Environment Variables

Create a `.env` file in the root directory:

```env
LANGCHAIN_API_KEY=your_langsmith_api_key
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=langsmith-chatbot

GROQ_API_KEY=your_groq_api_key
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

---

## 📊 LangSmith Dashboard

Monitor and debug LLM interactions at:
👉 https://smith.langchain.com

You can view:

* Prompt execution
* Model responses
* Token usage
* Latency
* Error traces

---

## ⚠️ Important Notes

* Ensure you are using a **valid Groq model**
* If model errors occur, check available models:

```python
from groq import Groq
client = Groq()
print([m.id for m in client.models.list().data])
```

* Do NOT commit `.env` file (add it to `.gitignore`)

---

## 🔥 Future Enhancements

* 🔄 Streaming responses (real-time typing)
* 🧠 Conversation memory
* 📎 Chat export (TXT/PDF)
* 📈 Usage analytics dashboard
* 🤖 Multi-agent system (LangGraph)

---

## 🎯 Use Case

This project demonstrates:

* LLM integration using wrappers
* Observability with LangSmith
* Production-style debugging of AI systems

Ideal for:

* Resume projects
* GenAI learning
* LLM debugging workflows

---

## 📜 License

This project is open-source and available under the MIT License.

---

## 🙌 Acknowledgements

* LangChain
* LangSmith
* Groq
* Streamlit

---
"# SmithChat-AI" 
"# SmithChat_AI" 
"# Smith_Chat-AI" 
