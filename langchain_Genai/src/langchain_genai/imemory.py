import os 
from dotenv import load_dotenv 
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from langchain.tools import tool,ToolRuntime
from langgraph.checkpoint.memory import InMemorySaver
# from Pydantic import BaseChatModel


load_dotenv()

#simple agent call , thru the agentic_call , inbuilt loop and asyn tool calls 
#dirteclty implement 

model = ChatOpenAI(model="auto", api_key=os.environ["api_key"], base_url=os.environ["base_url"])

tool
def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"

agent = create_agent(model=model, 
tools=[get_weather], 
system_prompt="You are a helpful assistant.",
checkpointer=InMemorySaver())



def ask(text: str, thread: str) -> str:
    cfg = {"configurable": {"thread_id": thread}}
    resp = agent.invoke({"messages": [HumanMessage(content=text)]}, cfg)
    return resp["messages"][-1].content


print(ask("My name is Vishesh.", "chat-1"))
print(ask("What is my name? also give me the weather of the nanital", "chat-1"))     # same thread
print(ask("My name is Apurvvv !", "chat-2")) 
print(ask("What is my name? also give the weather of the nepal", "chat-2"))   

print(agent.get_state({"configurable": {"thread_id": "chat-1"}}).values["messages"])


#long term memory is just overall users chat context or system information 
# excutent using store form db or inmemory using namespace,key , and Text 

