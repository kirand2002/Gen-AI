from langchain_ollama import ChatOllama
from pydantic import BaseModel,Field
from typing import List



model1 = "llama3.2:latest"

llm = ChatOllama(model=model1)

class Book(BaseModel):
    book: str = Field(description =  "book Name")
    published: int = Field(description = "published year")
    author: str = Field(description = "book author")

class Books(BaseModel):
    book_list: List[Book] = Field(description = "collection of books")

llm_structured = llm.with_structured_output(Books)

res = llm_structured.invoke("give best 2 sci-fi book")

lis = res.model_dump()

print(lis)


