from langchain_ollama import ChatOllama
from pydantic import BaseModel,Field

text = "Hey I'm Kiran , My age is 24 , you can reach me out at kiran@h=gmail.com"

model1 = "llama3.2:latest"

llm = ChatOllama(model=model1)

class UserDetails(BaseModel):
    name: str = Field(description =  "Complete Name")
    age: int = Field(description = "user's age")
    email: str = Field(description = "user's email")

llm_structured = llm.with_structured_output(UserDetails)

res = llm_structured.invoke(text)

lis = res.model_dump()

print(lis)


