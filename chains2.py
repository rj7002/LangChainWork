import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_community.chat_message_histories import ChatMessageHistory
load_dotenv()

model = ChatOpenAI(
    model="gpt-oss-120b",
    temperature=0.7,
    api_key=os.getenv("LLM_API_KEY"),
    base_url=os.getenv("BASE_URL"),
)

template = """
You are a professional basketball scout. Give me a professional, comprehensive, detailed breakdown of {player}
"""

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a professional basketball scout. Give me a professional, comprehensive, detailed breakdown of {player} formatted nicely in JSON"),
    ]
)

chain = prompt | model | JsonOutputParser()

output = chain.invoke({"player" : "Stephen Curry"})

print(output)