from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()

llm=ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.5,
    max_tokens=1000
)


template=ChatPromptTemplate.from_messages([
    ("system","You are {domain} expert teacher"),
    ("human","exaplin this {topic} with examples")
])

formatted_prompt1=template.format_messages(
    domain="python",
    topic="decoraters"
)
formatted_prompt=template.invoke({
    "domain":"python",
    "topic":"decoraters"
})

# print(type(formatted_prompt))
# print(formatted_prompt.to_messages())

# print("_______________------------___________")
# print(type(formatted_prompt1))

# this is simple way to do this 
# response=llm.invoke(formatted_prompt)

# print(response.content)


# LECL langchain expression language we used | operator to coneect the two components

chain = template | llm

response=chain.invoke({
    "domain":"python",
    "topic":"decorators"
})
print(response.content)