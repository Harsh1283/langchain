from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm=ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7,
    max_tokens=1000
)

response=llm.invoke("exaplin langvhain in simple words")

print(response.content)