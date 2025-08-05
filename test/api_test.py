from openai import OpenAI
# aliyun_api_key = 'sk-fYFbpOmfCoiLHFmdXoJzRlCRPpPlSoICL26vVoBjTHwp4jbQ'
aliyun_api_key = 'sk-120273b8d9054f76809a099adfcda201'
client = OpenAI(
    api_key=aliyun_api_key,
    # base_url="https://sg.uiuiapi.com/v1"
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

response = client.chat.completions.create(
    model="qwen-max",
    messages=[
        {'role': 'user', 'content': "你是谁？"}
    ]
)

# 打印完整回答内容
print(response.choices[0].message.content)