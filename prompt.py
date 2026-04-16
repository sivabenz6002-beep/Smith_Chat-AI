from langchain_core.prompts import ChatPromptTemplate

def get_prompt():
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful, intelligent AI assistant. Answer clearly and concisely."),
        ("human", "{input}")
    ])
    return prompt