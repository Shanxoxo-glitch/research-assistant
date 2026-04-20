from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os
load_dotenv()
model=ChatOpenAI(
    model='stepfun/step-3.5-flash:free',
    temperature=0.5,
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    max_tokens=10
)
result=model.invoke("write a line about cricket")
print(result)
