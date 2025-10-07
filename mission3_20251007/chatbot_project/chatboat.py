# .env 파일에서 환경 변수를 불러오는 라이브러리
from dotenv import load_dotenv

# Streamlit 라이브러리
import streamlit as st

# LangChain 관련 라이브러리
from langchain_openai import ChatOpenAI  # 최신 LangChain 방식에 맞춰 수정
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain.memory import ConversationBufferWindowMemory

# --- 1. 환경 변수 로드 ---
# 스크립트 시작 시 .env 파일의 내용을 환경 변수로 로드합니다.
# 이제 os.getenv("OPENAI_API_KEY") 또는 라이브러리가 자동으로 키를 인식합니다.
load_dotenv()

# --- (삭제) 불필요한 코드 제거 ---
# import os
# os.environ["OPENAI_API_KEY"] = "sk-" # 이 줄은 보안상 매우 좋지 않으므로 삭제합니다.
# from decouple import config # python-dotenv를 사용하므로 더 이상 필요 없습니다.


# --- 2. 프롬프트 템플릿 정의 ---
# 역할과 대화 기록, 질문을 포함하는 프롬프트 템플릿을 설정합니다.
prompt = PromptTemplate(
    input_variables=["chat_history", "question"],
    template="""You are a helpful AI assistant. You are
    currently having a conversation with a human. Answer the questions as best as you can.
    
    chat_history: {chat_history}
    Human: {question}
    AI:"""
)

# --- 3. LLM 및 메모리 설정 ---
# OpenAI 챗 모델을 초기화합니다. (temperature=0은 일관성 있는 답변을 생성)
llm = ChatOpenAI(temperature=0, model_name='gpt-4o-mini')

# 대화 기록을 저장할 메모리를 설정합니다. k=4는 최근 4개의 대화만 기억하도록 합니다.
memory = ConversationBufferWindowMemory(memory_key="chat_history", k=4) 

# LLM, 프롬프트, 메모리를 연결하여 대화 체인(LLMChain)을 생성합니다.
llm_chain = LLMChain(
    llm=llm,
    memory=memory,
    prompt=prompt
)

# --- 4. Streamlit UI 설정 ---
# 웹 앱의 제목을 설정합니다.
st.title("🤖 RAG 챗봇 어시스턴트")

# 세션 상태(session_state)에 'messages'가 없으면 초기화합니다.
# session_state는 사용자가 앱과 상호작용하는 동안 변수를 유지하는 공간입니다.
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "안녕하세요! 무엇을 도와드릴까요?"}
    ]

# 이전 대화 내용을 모두 화면에 표시합니다.
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# --- 5. 사용자 입력 처리 ---
# 채팅 입력창을 생성하고, 사용자가 입력한 내용을 user_prompt 변수에 저장합니다.
if user_prompt := st.chat_input("여기에 메시지를 입력하세요..."):
    # 사용자가 입력한 메시지를 세션 상태와 화면에 추가합니다.
    st.session_state.messages.append({"role": "user", "content": user_prompt})
    with st.chat_message("user"):
        st.write(user_prompt)

    # --- 6. AI 응답 생성 및 표시 ---
    # 마지막 메시지가 사용자의 메시지일 경우에만 AI 응답을 생성합니다.
    # (AI가 응답을 생성한 후 또 생성하는 것을 방지)
    if st.session_state.messages[-1]["role"] == "user":
        # AI 응답 대기 중에 스피너(로딩 애니메이션)를 표시합니다.
        with st.chat_message("assistant"):
            with st.spinner("생각 중..."):
                # LLMChain을 실행하여 AI 응답을 생성합니다.
                ai_response = llm_chain.predict(question=user_prompt)
                
                # 생성된 AI 응답을 화면에 표시합니다.
                st.write(ai_response)
        
        # AI 응답을 세션 상태에 추가하여 대화 기록을 저장합니다.
        new_ai_message = {"role": "assistant", "content": ai_response}
        st.session_state.messages.append(new_ai_message)