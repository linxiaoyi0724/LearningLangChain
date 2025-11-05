# DeepSeek api 调用方式兼容openai, 可以通过openai SDK 调用deepseek
import os
from openai import OpenAI

# 去deepseek 官网购买tokern,并将DEEPSEEK_API_KEY设置到环境变量中
os.environ['DEEPSEEK_API_KEY'] = 'xxxxxxxxxxx'

client = OpenAI(api_key=os.environ['DEEPSEEK_API_KEY'], base_url="https://api.deepseek.com")

response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role": "system", "content": "You are a helpful assistant"},
        {"role": "user", "content": "Hello, 你叫什么名字"},
    ],
    stream=False
)

print(response.choices[0].message.content)




