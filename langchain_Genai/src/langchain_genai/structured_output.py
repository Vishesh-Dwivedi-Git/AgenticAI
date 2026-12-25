from pydantic import BaseModel, Field

class WeatherReport(BaseModel):
    city: str
    temperature_c: float = Field(description="Temperature in Celsius")
    summary: str = Field(description="One sentence summary")


@tool
def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"{city}: 18°C, light rain"

agent = create_agent(model=model, tools=[get_weather], response_format=WeatherReport)

r = agent.invoke({"messages": [HumanMessage(content="weather in Paris")]})
print(r["structured_response"])
print(type(r["structured_response"]))


report = r["structured_response"]
print(report.city, report.temperature_c)
print(report.model_dump())          # a plain dict, e.g. to return as JSON from an API
