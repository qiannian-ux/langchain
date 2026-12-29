
from langchain_deepseek import ChatDeepSeek
import os
from dotenv import load_dotenv
load_dotenv()
# 验证 API Key 是否加载成功
api_key = os.getenv("DEEPSEEK_API_KEY")
if api_key:
    # 只显示前8位和后4位，避免泄露完整 Key
    print(f"API Key 已加载: {api_key[:8]}...{api_key[-4:]}")
else:
    print("警告：未找到 DEEPSEEK_API_KEY，请检查 .env 文件")


# 建议将 API Key 放在环境变量中，或者直接在此处赋值（生产环境请勿硬编码）
# os.environ["DEEPSEEK_API_KEY"] = "sk-你的DeepSeek密钥"

# 初始化模型
llm = ChatDeepSeek(
    model="deepseek-flash",  # DeepSeek V4 模型名称
    api_key=api_key,         # 填入你的 DeepSeek API Key
    temperature=0.7,
    max_tokens=1024
)

# 测试一下
for chunk in llm.stream("你好"):
    print(chunk.content, end="", flush=True)