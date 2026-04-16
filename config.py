from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()

# Optional: access variables if needed
LANGCHAIN_API_KEY = os.getenv("LANGCHAIN_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")