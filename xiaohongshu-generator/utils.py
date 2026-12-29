from prompt_template import system_template_text, user_template_text
from langchain_core.prompts import ChatPromptTemplate
from langchain_deepseek import ChatDeepSeek
from langchain_core.output_parsers import PydanticOutputParser
from xiaohongshu_model import Xiaohongshu

import os
from dotenv import load_dotenv

load_dotenv()


def generate_xiaohongshu(theme, api_key):
    prompts = ChatPromptTemplate.from_messages([('system', system_template_text), ('user', user_template_text)])
    llm = ChatDeepSeek(model='deepseek-flash', api_key=api_key)
    output_parser = PydanticOutputParser(pydantic_object=Xiaohongshu)
    chain = prompts | llm | output_parser
    result = chain.invoke({
        "parser_instructions": output_parser.get_format_instructions(),
        "theme": theme
    })
    # print(output_parser.get_format_instructions())
    return result


# print(generate_xiaohongshu("大模型", os.getenv("DEEPSEEK_API_KEY")))
