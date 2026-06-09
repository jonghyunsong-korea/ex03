import streamlit as st
from dotenv import load_dotenv
import os
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage

# 1. 환경변수 로드 (.env 파일에서 API 키 가져오기)
load_dotenv()

st.title("🤖 랭체인 기반 AI 챗봇")

# 2. 세션 상태 초기화 (대화 기록 저장용)
if "messages" not in st.session_state:
    st.session_state.messages = []

# 3. 이전 대화 기록 화면에 출력
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# 4. 사용자 입력 처리
if prompt := st.chat_input("메시지를 입력하세요."):
    # 사용자 메시지 화면 출력 및 저장
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 5. LLM 호출 및 응답 처리
    chat_model = ChatOpenAI(model_name="gpt-3.5-turbo", temperature=0.7)
    response = chat_model.invoke(prompt).content

    # AI 응답 화면 출력 및 저장
    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.markdown(response)