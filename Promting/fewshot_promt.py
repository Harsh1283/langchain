from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate , FewShotChatMessagePromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
load_dotenv()


llm=ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.5,
    max_tokens=600
)
parser =StrOutputParser()

# it stores the exaples
example=[
    {
        "review":"The food was amazing",
        "sentiment":"Positive"
    },
     {
        "review": "The service was terrible",
        "sentiment": "Negative"
    }
]

#it defines the format of each example
example_template=ChatPromptTemplate.from_messages([
    ("human","Review : {review}"),
    ("ai","Sentiment : {sentiment}")
])

#format of all examples
few_shot_promt=FewShotChatMessagePromptTemplate(
    examples=example,
    example_prompt=example_template
)

#Combines system instruction, examples and actual user input.
final_promt=ChatPromptTemplate.from_messages([
    ("system","Classify the sentiment of the review."),
    few_shot_promt,
    ("human","Review: {review}")
])

chain = final_promt | llm | parser

response=chain.invoke({
    "review": "The product is excellent"
})

print(response)