from openai import OpenAI
from dotenv import load_dotenv
import os
import json

load_dotenv() 

client=OpenAI(
      base_url=os.environ["base_url"],
    api_key=os.environ["api_key"],
)



# response = client.chat.completions.create(
#     model="auto",
#     messages=[{"role": "user", "content": "who is the prime minister of india"}],
# )
# print(response.choices[0].message.content)


tools = [
    {
        "type": "function",
        "name": "get_horoscope",
        "strict": True,
        "description": "Get today's horoscope for an astrological sign.",
        "parameters": {
            "type": "object",
            "properties": {
                "sign": {
                    "type": "string",
                    "description": "An astrological sign like Taurus or Aquarius",
                },
            },
            "required": ["sign"],
            "additionalProperties": False,
        },
    },
]

def get_horoscope(sign):
    return f"{sign}: Next Tuesday you will befriend a baby otter."


message=[{"role":"user", "content":"what is my horoscope? I m an Aquarius"}]    




while True: 
    while True:
        response = client.chat.completions.create(
    model="auto",
    messages=message,
    tools=tools,)

        output=response.choices[0].message
        message.append(output)
        if not output.tool_calls:                 # final answer
            break

        for item in output.tool_calls:
            if item.function.name == "get_horoscope":
                sign = json.loads(item.function.arguments)["sign"]
                horoscope = get_horoscope(sign)

            # 4. Provide function call results to the model
                message.append({
            "role": "tool",
            "tool_call_id": item.id,
            "content": horoscope,
        })
            #     response = client.chat.completions.create(
            # model="auto",
            # messages=message,
            # tools=tools,)
                print("Tool called ! ")
                # print(response.choices[0].message.content)
                # message.append(response.choices[0].message)
    
    print(output.content)
    
    inputText=input("Enter the Prompt :  ")

    if inputText.strip().lower()=="exit": break

    message.append({"role": "user", "content": inputText})

print("exited from the Agent")








