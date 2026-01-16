import base64
from io import StringIO
from langchain.chat_models import init_chat_model
import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain.messages import HumanMessage
import pandas as pd
from tavily import TavilyClient
import streamlit as st 
from langchain_openai import ChatOpenAI

st.title("Chef Agent App")
load_dotenv()

model = ChatOpenAI(
    api_key=os.getenv("LLM_API_KEY"),
    base_url=os.getenv("BASE_URL"),
    model="Llama-4-Maverick-17B-128E-Instruct",
    temperature=0.0,
)

print(os.getenv("TAVILY_API_KEY"))

tavily_client = TavilyClient(os.getenv("TAVILY_API_KEY"))

@tool
def search_recipes(ingredients):
    """
    Search for recipes that can be made with the ingredients provided
    """
    query = f"Find recipes that contain these ingredients: {ingredients}"
    results = tavily_client.search(query)
    return str(results)

system_prompt = """
You are a professional chef. You will search the web to find recipe suggestions from the provided ingredients a user gives you. Return recipe suggestions and the links to each recipe where you found it.
"""

agent = create_agent(
    model=model,
    tools=[search_recipes],
    system_prompt=system_prompt
)
ingredients = st.text_input("Input ingredients")

if st.checkbox("Upload photo"):
    image = st.file_uploader("Upload image of ingredients")
    bytes_data = image.getvalue()
    base64_str = base64.b64encode(bytes_data).decode("utf-8")

    multimodal_question = HumanMessage(content=[
        {"type":"text","text":"Find recipes based on the image of ingredients provided and show the link to each recipe where you searched and found the recipe."},
        {"type": "image","base64":base64_str,"mime_type":"image/png"}
    ])

    response = agent.invoke(
    {"messages":[multimodal_question]}
    )

    st.write(response['messages'][-1].content)
# elif st.checkbox("Say ingredients"):
#     st.write("Finish")
#     audio = st.audio_input("Say ingredients")
#     bytes_data = audio.getvalue()
#     base64_str = base64.b64encode(bytes_data).decode("utf-8")

#     multimodal_question = HumanMessage(content=[
#         {"type":"text","text":"Find recipes based on the audio of ingredients provided and show the link to each recipe where you searched and found the recipe."},
#         {"type": "audio","base64":base64_str,"mime_type":"audio/wav"}
#     ])

#     response = agent.invoke(
#     {"messages":[multimodal_question]}
#     )

#     st.write(response['messages'][-1].content)
else:
    response = agent.invoke(
        {"messages" : [HumanMessage(content=f"These are my ingredients: {ingredients}. What can I make?")]}
    )

    st.write(response['messages'][-1].content)

