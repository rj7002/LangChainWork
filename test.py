from langchain.chat_models import init_chat_model
import os
from dotenv import load_dotenv
from langchain.agents import create_agent

load_dotenv()

model = init_chat_model(
    api_key=os.getenv("LLM_API_KEY"),
    base_url=os.getenv("BASE_URL"),
    model="gpt-oss-120b",
    temperature=0.0,
)

agent = create_agent(model=model)

from langchain.messages import HumanMessage

response = agent.invoke(
    {"messages" : [HumanMessage(content="What is the capital of the Moon?")]}
)

print(response)

from langchain_community.agent_toolkits import PlayWrightBrowserToolkit
from langchain_community.tools.playwright.utils import create_sync_playwright_browser
sync_browser = create_sync_playwright_browser()
toolkit = PlayWrightBrowserToolkit.from_browser(sync_browser=sync_browser)
tools = toolkit.get_tools()