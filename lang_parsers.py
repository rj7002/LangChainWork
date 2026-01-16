import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_openai import ChatOpenAI
from langchain.messages import HumanMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
load_dotenv()

otherprompt = """Format the output as JSON with the following keys:
 "job_title" 
"phone_number" 
"email" 
"meeting_day" 
"meeting_time"
"""

email_prompt = """
Format the output as JSON with the following keys:
 "job_title" 
"phone_number" 
"email" 
"meeting_day" 
"meeting_time"

{email}
"""

email = """
Dear Jane,

I hope you’re doing well.

I am writing to request a brief meeting next week to review the **Q2 sales forecast** for the West‑Coast region. Specifically, I would like to:

1. **Validate the assumptions** used in the latest model (especially the impact of the new pricing tier).  
2. **Identify any data gaps** that could affect our accuracy.  
3. **Agree on the final numbers** that will be presented to senior leadership on 22 May.

Would **Tuesday, 12 May at 10:30 am PT** work for you? If not, please let me know a few alternative slots that fit your schedule, and I’ll do my best to accommodate.

I’ve attached the draft forecast spreadsheet and a one‑page executive summary for your reference. Please feel free to review them beforehand and share any initial thoughts you may have.

Thank you for your time and assistance. I look forward to our discussion.

Best regards,

**Alex Martinez**  
Senior Sales Analyst | West‑Coast Market  
Acme Corp.  
Phone: (555) 123‑4567 | Mobile: (555) 987‑6543  
Email: alex.martinez@acmecorp.com  
[acmecorp.com](https://www.acmecorp.com)  
"""

prompt_template = ChatPromptTemplate.from_template(email_prompt)

formatted_prompt = prompt_template.format(email=email)

model = ChatOpenAI(
    model="gpt-oss-120b",
    # stream_usage=True,
    temperature=0.7,
    # max_tokens=None,
    # timeout=None,
    # reasoning_effort="low",
    # max_retries=2,
    api_key=os.getenv("LLM_API_KEY"),  
    base_url=os.getenv("BASE_URL"),
    # organization="...",
    # other params...
)
# print(formatted_prompt)
data = model.invoke(formatted_prompt)
output_parser = JsonOutputParser()
data_json = output_parser.invoke(data)

print(data_json['email'])

print(type(data_json))