from langchain_groq import ChatGroq
from prompt import get_prompt

def get_llm_chain():
    llm = ChatGroq(
        model="llama-3.1-8b-instant",   # ✅ working model
        temperature=0.7
    )

    prompt = get_prompt()
    chain = prompt | llm

    return chain