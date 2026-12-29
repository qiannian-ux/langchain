from langchain_core.prompts import FewShotChatMessagePromptTemplate, ChatPromptTemplate
import os
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("DEEPSEEK_API_KEY")

example_prompt = ChatPromptTemplate.from_messages(
    [
        ("human",
         "格式化输出信息:\n当前语言->{input_language}\n目标语言->{output_language}\n翻译文本->{input_text}\n风格->{style}"),
        ("ai", "当前语言->{current_language}\n目标语言->{target_language}\n翻译结果->{final_result}\n风格->{style}")
    ]
)
examples = [{
    'input_language':"中文",
    'output_language':"英文",
    'input_text':"我认为你很帅",
    'current_language':"中文",
    'target_language':"英文",
    'final_result':"I think you're very handsome",
    'style':"正常"
}, {
    'input_language':"英文",
    'output_language':"中文",
    'input_text':"I think you're very handsome",
    'current_language':"英文",
    'target_language':"中文",
    'final_result':"我认为你很帅",
    'style':"正常"
}]

few_shot_template = FewShotChatMessagePromptTemplate(
    example_prompt=example_prompt,
    examples=examples
)

final_prompt_template = ChatPromptTemplate.from_messages([
    few_shot_template,
    ("human", "{input}")
])

final_prompt=final_prompt_template.invoke({'input':'格式化输出信息:\n当前语言->中文\n目标语言->日语\n翻译文本->我很好\n风格->搞笑'})
print(final_prompt.messages)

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

response=llm.invoke(final_prompt)
print(response.content)