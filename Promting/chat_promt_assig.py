from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
load_dotenv()

llm=ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.5,
    max_tokens=600
)
parser=StrOutputParser()

template=ChatPromptTemplate.from_messages([
    ("system","You are an expert technical interviewer for {role}"),
    ("human","Generate {count} interview questions about {technology}")
])

chain = template | llm | parser

response=chain.invoke({
    "role":"backend",
    "count":5,
    "technology":"Fastapi"
})

print(response)