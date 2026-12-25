from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url=os.environ["base_url"],
    api_key=os.environ["api_key"],
)

response = client.chat.completions.create(
    model="auto",
    messages=[{"role": "user", "content": "Hello BCAI"}],
)
print(response.choices[0].message)


