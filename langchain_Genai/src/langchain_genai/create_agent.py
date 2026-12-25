import os 
from dotenv import load_dotenv 
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI




load_dotenv()



def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"

model = ChatOpenAI(model="auto", api_key=os.environ["api_key"], base_url=os.environ["base_url"])

agent=create_agent(model=model,tools=[get_weather])

resp = agent.invoke({"messages": [{"role": "user", "content": "what is the weather in up"}]})

print(resp["messages"][-1].content)   # just the final reply



