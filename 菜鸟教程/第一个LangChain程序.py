from langchain_deepseek import ChatDeepSeek
from langchain_core.prompts import ChatPromptTemplate
import os
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("DEEPSEEK_API_KEY")

llm = ChatDeepSeek(model="deepseek-flash", api_key=api_key)
chat_prompt_template = ChatPromptTemplate.from_template("你好，我是{username}，请复述我的名字")
chain = chat_prompt_template | llm
result = chain.invoke({"username": "小米"})
print(result.content)
