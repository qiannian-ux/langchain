from langchain.tools import tool
from langchain.agents import create_agent
import os
from dotenv import load_dotenv
from langchain_deepseek import ChatDeepSeek
load_dotenv()
# 验证 API Key 是否加载成功
api_key = os.getenv("DEEPSEEK_API_KEY")

@tool()
def get_weather(place: str) -> list:
    """查询指定城市的模拟天气数据。"""
    weather = {
        "成都": ["晴天", '9度'],
        "北京": ["小雨", '6度']
    }
    return weather.get(place, f'目前未能查询到{place}的天气，请稍后再试')


llm = ChatDeepSeek(model='deepseek-flash',api_key=api_key)
agent = create_agent(
    model=llm,
    tools=[get_weather],
    system_prompt=(
        "你是一名中文 AI 助手。"
        "回答天气问题时，必须先调用 get_weather。"
        "get_weather 返回的是模拟数据，不是实时天气。"
        "涉及需要精确计算的算术题时，优先使用 calculate。"
        "如果工具没有相关数据，不要编造结果。"
    ))
# 执行 Agent
result = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": "成都的模拟天气怎么样？"
            }
        ]
    }
)
for message in result["messages"]:

    print("消息类型：", message.type)

    # 查看模型请求的工具调用
    if message.type == "ai" and message.tool_calls:
        for call in message.tool_calls:
            print("工具名称：", call["name"])
            print("工具参数：", call["args"])

    # 查看工具返回结果
    if message.type == "tool":
        print("工具名称：", message.name)
        print("工具结果：", message.content)

    # 查看模型回答
    if message.type == "ai" and not message.tool_calls:
        print("AI 回复：", message.content)

    print("-" * 40)
