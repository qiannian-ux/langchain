import streamlit as st
from utils import generate_script

st.title("视频脚本生成器")
with st.sidebar:
    api_key=st.text_input("请输入api_key:",type="password")
    st.markdown('[去获取 deepseek api 密钥](https://platform.deepseek.com/usage)')
title=st.text_input("请输入视频主题：")
duration=st.number_input("请输入视频的大致时长：",min_value=0.1,step=0.1,value=0.5)
temperature=st.slider("请输入模型的创造性（创造性越大，模型结果越多样：",max_value=2.0,min_value=0.1,value=0.2,step=0.1)
submit=st.button("生成视频脚本")
if submit and not api_key:
    st.info("请输入密钥")
    st.stop()
if submit and not title:
    st.info("请输入视频主题")
    st.stop()
if submit:
    with st.spinner(("AI正在思考中......")):
        title,script=generate_script(title,duration,temperature,api_key)
        st.success("脚本生成成功！")
        st.subheader("视频标题：")
        st.write(title)
        st.subheader("视频脚本：")
        st.write(script)
        with st.expander("抽象"):
            st.write("你干嘛！哎哟~~~")