import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate
import streamlit as st
load_dotenv()

model = ChatOpenAI(
    model="gpt-oss-120b",
    temperature=0.7,
    api_key=os.getenv("LLM_API_KEY"),
    base_url=os.getenv("BASE_URL"),
)

st.title("Joke Generator")


template = """
You are a professional comedian, please come up with a joke about {topic} in this style: {style}
"""

prompt = ChatPromptTemplate.from_template(template)

topic = st.text_input("Enter topic")

style = st.selectbox("Select style", ["Knock-Knock", "Roast", "Sarcastic", "Random"])

chain = prompt | model

submit = st.button("Submit")

if submit:
    with st.spinner("Generating joke..."):
        result = chain.invoke({
            "topic" : topic,
            "style" : style
        })


        with st.expander("View joke"):
            st.write(result.content)
        st.success("Joke Generated!")