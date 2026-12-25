import os 
from dotenv import load_dotenv 
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from datetime import datetime
from zoneinfo import ZoneInfo
from langchain_core.tools import tool
from langchain.agents import create_agent
from langchain.messages import HumanMessage

load_dotenv()

#simple agent call , thru the agentic_call , inbuilt loop and asyn tool calls 
#dirteclty implement 

model = ChatOpenAI(model="auto", api_key=os.environ["api_key"], base_url=os.environ["base_url"])

@tool
def get_time(timezone: str) -> str:
    """Get the current time in an IANA timezone, e.g. Asia/Tokyo or Europe/Paris."""
    return datetime.now(ZoneInfo(timezone)).strftime("%Y-%m-%d %H:%M:%S")


@tool 
def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"



agent = create_agent(model=model, tools=[get_weather, get_time] )
resp=agent.invoke({"messages":[HumanMessage(content="tell me about the time and weather in paris")]})


print(resp["messages"][-1].content)

tool_msgs = [m for m in resp["messages"] if m.type == "tool"]
for t in tool_msgs:
    print(t.name, t.tool_call_id, t.content)

messages = []


#simple chatting with the agent
while True:
    user = input("you : ")
    if user.strip().lower() == "exit":
        break

    messages.append(HumanMessage(content=user))
    resp = agent.invoke({"messages": messages})
    messages = resp["messages"]                  # the agent returns the FULL updated history

    print("agent:", messages[-1].content)
