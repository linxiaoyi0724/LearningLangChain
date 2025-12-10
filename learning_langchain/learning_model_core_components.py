from langchain.chat_models import init_chat_model
from langchain.tools import tool


conversation = [
    {"role": "system", "content": "You are a helpful assistant that translates English to Chinese."},
    {"role": "user", "content": "Translate: I love programming."},
    {"role": "assistant", "content": "我爱编程."},
    {"role": "user", "content": "Translate: I love building applications."}
]

model = init_chat_model(
    "deepseek-chat",
    api_key = "sk-fa13e5a983e548d9a2a7c8885ef50935",
    temperature=0.7,
    timeout=30,
    max_tokens=1000,
)

# response = model.invoke(conversation)
# print(response)

# 流式输出结果
# for chunk in model.stream(conversation):
#     print(chunk.text, end="|", flush=True)



'''
# 批次送入请求，并一起返回
responses = model.batch([
    "Why do parrots have colorful feathers?",
    "How do airplanes fly?",
    "What is quantum computing?"
])

for response in responses:
    print(response)
'''

'''
# 批次送入请求，一个一个返回
for response in model.batch_as_completed([
    "Why do parrots have colorful feathers?",
    "How do airplanes fly?",
    "What is quantum computing?"
], config={
    "max_concurrency": 5,
}):
    print(response)
'''


#Tool calling

@tool
def get_weather(location: str)->str:
    """Get weather at location"""
    return f"It's sunny in {location}."


# model_with_tool = model.bind_tools([get_weather])
# response = model_with_tool.invoke("What is weather like in Boston?")
# for tool_call in response.tool_calls:
#     print(f"Tool: {tool_call['name']}")
#     print(f"Args: {tool_call['args']}")

# Too execution loop
model_with_tools = model.bind_tools([get_weather])
messages = [{"role": "user", "content": "What's the weather in Boston?"}]
ai_msg = model_with_tools.invoke(messages)
messages.append(ai_msg)

for tool_call in ai_msg.tool_calls:
    tool_result = get_weather.invoke(tool_call)
    messages.append(tool_result)

final_response = model_with_tools.invoke(messages)
print(final_response.text)




