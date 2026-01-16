import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_openai import ChatOpenAI
from langchain.messages import HumanMessage
from langchain_core.prompts import ChatPromptTemplate
load_dotenv()



model = ChatOpenAI(
    model="gpt-oss-120b",
    # stream_usage=True,
    temperature=0.7,
    # max_tokens=None,
    # timeout=None,
    # reasoning_effort="low",
    # max_retries=2,
    api_key=os.getenv("LLM_API_KEY"),  # If you prefer to pass api key in directly
    base_url=os.getenv("BASE_URL"),
    # organization="...",
    # other params...
)

template_string = """
Write a African American Vernacular English style poem about {name} that rhymes in ABAB format
"""

prompt_template = ChatPromptTemplate.from_template(template_string)

message = prompt_template.format_messages(name="Malik Nabers")

res = model.invoke(message)

print(res.text)