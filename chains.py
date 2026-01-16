import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate
load_dotenv()

model = ChatOpenAI(
    model="gpt-oss-120b",
    temperature=0.7,
    api_key=os.getenv("LLM_API_KEY"),
    base_url=os.getenv("BASE_URL"),
)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert in {topic}."),
    ("human", "{question}")
])

chain = prompt | model

result = chain.invoke({
    "topic": "soccer",
    "question": "What is tiki taka"
})

print(result.content)
