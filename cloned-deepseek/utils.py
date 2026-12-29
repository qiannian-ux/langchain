from langchain_deepseek import ChatDeepSeek
from langchain_core.prompts import ChatPromptTemplate
from langchain_classic.chains import ConversationChain
from langchain_classic.memory import ConversationBufferMemory
import os
import json
from dotenv import load_dotenv
load_dotenv()

def get_chat_response(prompt,memory,deepseek_api_key):
    llm = ChatDeepSeek(model='deepseek-flash',api_key=deepseek_api_key)
    chain=ConversationChain(llm=llm,memory=memory)
    response=chain.invoke({"input":prompt})
    print(response)
    return response['response']

if __name__ == "__main__":
    memory=ConversationBufferMemory(return_messages=True)
    print(get_chat_response("你好，我是小米。", memory, os.getenv("DEEPSEEK_API_KEY")))
    print(get_chat_response("你好，你知道我的名字吗？", memory, os.getenv("DEEPSEEK_API_KEY")))

