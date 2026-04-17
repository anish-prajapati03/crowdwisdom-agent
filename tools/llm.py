from langchain_mistralai import ChatMistralAI
from dotenv import load_dotenv

load_dotenv()

def llm(temperature=0.5):
    return ChatMistralAI(
        model="mistral-small-2506",
        temperature=temperature
    )
