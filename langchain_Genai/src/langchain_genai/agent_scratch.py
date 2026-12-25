import os 
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain.messages import HumanMessage, AIMessage, SystemMessage ,ToolMessage



load_dotenv()
#or can use init_chat_model
model = ChatOpenAI(model="auto", api_key=os.environ["api_key"], base_url=os.environ["base_url"])

# print(model)

# print(model.invoke("hi how are u ! "))

resp=model.invoke("hi tell me about the RAGGGGG")

# print(resp.content)


# streamingggg 
respp=model.stream("tell me about the RAG and AI job market")

# for mess in respp: 
#     print(mess.content,end="|",flush=True)

def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"

model_with_tools = model.bind_tools([get_weather]) 
messages = [SystemMessage(content="You are a helpful agent.")] 
messages.append(HumanMessage(content=input("you : ")))


while True: 
    ai=model_with_tools.invoke(messages)
    messages.append(ai)

    if ai.tool_calls:
        for call in ai.tool_calls:                         # args are already a dict
            result = str(get_weather(**call["args"]))
            messages.append(ToolMessage(content=result, tool_call_id=call["id"]))
        continue
    
    print(messages[-1].content)

    user=input("you : ")
    if user.strip().lower() == "exit":
        break
    messages.append(HumanMessage(content=user))


print("Jai shree ram")

    



