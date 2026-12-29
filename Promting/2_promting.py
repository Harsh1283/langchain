from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()

# creating llm
llm=ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7,
    max_tokens=1000
)


# creating a template

promt = PromptTemplate.from_template(
    "exaplin this {topic} with {numbers} examples"   # topic is dynamic keyword
)

formatted_promt = promt.format(topic="python decoraters",numbers=3)

response=llm.invoke(formatted_promt)  # passing formatted promt in llm

print(response.content)

