import streamlit as st
from utils import generate_xiaohongshu

st.title("爆款小红书写作助手🖊")
with st.sidebar:
    api_key=st.text_input("请输入api_key:",type="password")
    st.markdown('[去获取 deepseek api 密钥](https://platform.deepseek.com/usage)')

theme=st.text_input("主题")
submit=st.button("生成图文")
if submit and not api_key:
    st.info("请输入你的deepseek api密钥")
    st.stop()
if submit and not theme:
    st.info("请输入生成内容的主题")
    st.stop()
if submit:
    with st.spinner(("AI正在创作中......")):
        result=generate_xiaohongshu(theme,api_key=api_key)
    st.divider()
    left_column,right_column=st.columns(2)
    with left_column:
        for i, title in enumerate(result.titles, 1):
            st.markdown(f"##### 小红书标题{i}")
            st.write(title)
    with right_column:
        st.markdown(f"##### 小红书文案")
        st.write(result.content)
    with st.expander("抽象"):
        st.write("你干嘛！哎哟~~~")