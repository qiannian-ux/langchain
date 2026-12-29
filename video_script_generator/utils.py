from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.prompts import SystemMessagePromptTemplate, AIMessagePromptTemplate, HumanMessagePromptTemplate,FewShotChatMessagePromptTemplate
import os
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("DEEPSEEK_API_KEY")


system_template_text = "你是一个专业的翻译，能够将{input_language}转换成{output_language},并且只会按用户要求输出翻译后的文本，绝不会有其他内容"
system_prompt_template = SystemMessagePromptTemplate.from_template(system_template_text)
print(system_prompt_template.input_variables)
system_prompt = system_prompt_template.format(input_language="中文", output_language="英文")
print(system_prompt.type)

human_template_text = "文本：'{text}'。语言风格:{style}。"
human_prompt_template = HumanMessagePromptTemplate.from_template(human_template_text)
human_prompt = human_prompt_template.format(text="我是好人，你是狼人", style="狼人杀风格")

print(human_prompt)

from langchain_deepseek import ChatDeepSeek

llm = ChatDeepSeek(
    model="deepseek-flash",
    temperature=0,
    max_tokens=None,
    timeout=None,
    max_retries=2,
    api_key=api_key
    # 其他参数...
)

# response = llm.invoke(
#     [system_prompt,
#      human_prompt
#      ]
# )
# print(response.content)
