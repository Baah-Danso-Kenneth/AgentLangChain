from langchain.agents import create_agent
from dotenv import load_dotenv


load_dotenv()

def get_weather(city: str) -> str:
    """Get weather for a given City."""
    return f"It's always sunny in {city}"


# Creating an agent
agent = create_agent(
    model="",
    tools=[get_weather],
    system_prompt = "You are a helpful assistant"
)



result = agent({"messages": [{"role": "user", "content": "What is the in San Francisco"}]})