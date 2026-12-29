from langchain_core.prompts import ChatPromptTemplate
from langchain_deepseek import ChatDeepSeek
import os
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("DEEPSEEK_API_KEY")
def generate_script(subject,video_length,temperature,api_key):
    title_template=ChatPromptTemplate.from_messages([("human","请为这个{subject}视频主题取一个合适的标题")])
    scripts_template=ChatPromptTemplate.from_messages(("human","""你是一个短视频赛道非常专业的博主，请根据以下标题和相关信息出一个优质吸引人的脚本。
    视频标题：{title}，视频时长：{duration}s，生成的脚本时长要严格符合要求（误差非必要就不要有）。
    要求开头抓住眼球，中间有干货，结尾有惊喜，视频脚本按照【开通，中间，结尾】风格，要吸引年轻用户，符合年轻用户审美。
    脚本可以结合搜索的网络信息或者知识库，但仅供参考，对不相干内容进行忽略。"""))

    model = ChatDeepSeek(model="deepseek-flash",api_key=api_key,temperature=temperature)
    title_chain=title_template|model
    script_chain=scripts_template|model
    title=title_chain.invoke({"subject":subject}).content
    scripts=script_chain.invoke({"title":title,"duration":video_length}).content
    return title,scripts


# print(generate_script("神探包青天", 30, 1.5, api_key))

