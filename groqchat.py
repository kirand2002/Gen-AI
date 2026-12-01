from langchain_groq import ChatGroq
from dotenv import load_dotenv

import os

load_dotenv()

api_keyy = os.getenv("groq_api_key")

llm = ChatGroq(model = "qwen/qwen3.8-27b",api_key = api_keyy)


res = llm.invoke("hi how are you")

print(res.content)

