"""
# static model

# 方式一
from langchain.agents import create_agent
from langchain.tools import tool

@tool
def tools():
    pass
agent = create_agent(
    'gpt-5',
    tools=[tool]
)

# 方式二
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
model = ChatOpenAI(
    model='gpt-5',
    temperature=0.1,
    max_tokens=1000,
    timeout=30
)
agent1 = create_agent(model, tools=[tools])
"""
from langchain.agents.middleware import ModelResponse, wrap_model_call, wrap_tool_call
from langchain_core.messages import ToolMessage

"""
# dynamic model
import os
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain.agents.middleware import wrap_model_call, ModelRequest,ModelResponse

os.environ['DEEPSEEK_API_KEY'] = 'xxxxxxxxxxx'


basic_model = ChatOpenAI(
    model='deepseek-chat',
    api_key=os.getenv('DEEPSEEK_API_KEY'),
    base_url='https://api.deepseek.com',
    temperature=0.3
)

advanced_model = ChatOpenAI(
    model='deepseek-chat',
    api_key=os.getenv('DEEPSEEK_API_KEY'),
    base_url='https://api.deepseek.com',
    max_tokens=2000
)

@wrap_model_call
def dynamic_model_selection(request: ModelRequest, handler) -> ModelResponse:
    message_count = len(request.state['messages'])

    if message_count > 10:
        model = advanced_model
    else:
        model = basic_model

    request.model = model
    return handler(request)

agent = create_agent(
    model = basic_model,
    middleware=[dynamic_model_selection]
)
"""




# Defining tools

from langchain.tools import tool
from langchain.agents import create_agent
import os
from langchain_openai import ChatOpenAI

@tool
def search(query: str) -> str:
    """Search for information."""
    return f"Results for query: {query}"

@tool
def get_weather(location: str) -> str:
    """Get weather information for a location."""
    return f"Weather in {location}: Sunny, 72F"

os.environ['DEEPSEEK_API_KEY'] = 'xxxxxxxxx'


model = ChatOpenAI(
    model='deepseek-chat',
    api_key=os.getenv('DEEPSEEK_API_KEY'),
    base_url='https://api.deepseek.com',
    temperature=0.3
)

# agent = create_agent(model, tools=[search, get_weather])

# Tool error handing
@wrap_tool_call
def handle_tool_errors(request, handler):
    try:
        return handler(request)
    except Exception as e:
        return ToolMessage(
            content=f"Tool Error: Please check  input and try again. ({str(e)})",
            tool_call_id=request.tool_call["id"]
        )

# agent = create_agent(
#     model=model,
#     tools=[search, get_weather],
#     middleware=[handle_tool_errors]
# )


# System Prompt
# agent = create_agent(
#     model=model,
#     tools=[search, get_weather],
#     system_prompt="You are a helpful assistant. Be concise and accurate."
# )


# Dynamic system prompt
from typing import TypedDict
from langchain.agents import create_agent
from langchain.agents.middleware import dynamic_prompt, ModelRequest

class Context(TypedDict):
    user_role: str

@dynamic_prompt
def user_role_prompt(request: ModelRequest) -> str:
    user_role = request.runtime.context.get('user_role','user')
    base_prompt = "You are a helpful assistant."

    if user_role == 'expert':
        return f"{base_prompt} Provide detailed technical responses."
    elif user_role == 'beginner':
        return f"{base_prompt} Explain concepts simply and avoid jargon."

    return base_prompt

agent = create_agent(
    model=model,
    tools=[search],
    middleware=[user_role_prompt],
    context_schema=Context
)

result = agent.invoke(
    {"message": [{
        "role": "user",
        "content": "Explain machine learning",
    }]},
    context={"user_role": "expert"}
)













