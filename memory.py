import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage

load_dotenv()

model = ChatOpenAI(
    model="gpt-oss-120b",
    temperature=0.7,
    api_key=os.getenv("LLM_API_KEY"),
    base_url=os.getenv("BASE_URL"),
)

# ---- MEMORY ----
conversation_history = []

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Ending conversation...")
        break

    # Add user message
    conversation_history.append(HumanMessage(content=user_input))

    # Invoke model WITH memory
    response = model.invoke(conversation_history)

    # Add assistant message
    conversation_history.append(AIMessage(content=response.content))

    print("Assistant:", response.content)
