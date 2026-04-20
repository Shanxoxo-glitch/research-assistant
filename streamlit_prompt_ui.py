from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import streamlit as st
import os
from pathlib import Path

load_dotenv(dotenv_path=Path(__file__).with_name(".env"), override=False)


def get_model():
    api_key = os.getenv("OPENROUTER_API_KEY") or os.getenv("OPENAI_API_KEY")
    if not api_key:
        st.error("Set OPENROUTER_API_KEY (or OPENAI_API_KEY) in .env, then restart Streamlit.")
        st.stop()

    os.environ.setdefault("OPENAI_API_KEY", api_key)

    return ChatOpenAI(
        model="nvidia/nemotron-3-super-120b-a12b:free",
        temperature=0.5,
        api_key=api_key,
        base_url="https://openrouter.ai/api/v1",
    )

st.header("research tool by shan");
user_input=st.text_area("enter your name and home address");
if st.button("summarize"):
    model = get_model()
    result=model.invoke(user_input);
    st.write(result.content);
