from langchain.agents import create_agent
import os

# 去deepseek 官网购买tokern,并将DEEPSEEK_API_KEY设置到环境变量中
os.environ['DEEPSEEK_API_KEY'] = 'xxxxxxx'

# function call 回掉查询天气的工具
def get_weather(city: str) -> str:
    """get weather data for a given city"""
    return f"It's always sunny in {city}"

agent = create_agent(
    model='deepseek-chat',
    tools=[get_weather],
    system_prompt='You are a helpful assistant',
)

message = agent.invoke(
    {
        "message": [{"role": "user", "content": "what is the weather in sf"}]
    }
)
print(message['messages'][0].content)