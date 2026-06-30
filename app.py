import streamlit as st
import google.generativeai as genai

# 웹페이지 탭 이름과 아이콘 설정 (반드시 가장 먼저 작성!)
st.set_page_config(
    page_title="메일 작성 에이전트",
    page_icon="💌"  # ✉️, 📧, 📨 등 원하는 편지 이모지로 바꿔도 돼!
)

# Streamlit Cloud의 비밀 설정(Secrets)에서 API 키를 안전하게 불러옴
API_KEY = st.secrets["GEMINI_API_KEY"]
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-2.5-flash')

st.title("맞춤형 메일 작성 에이전트💌")

st.subheader("1. 기본 정보")
col1, col2 = st.columns(2)
with col1:
    sender = st.text_input("발신자 (나의 역할/소속)")
with col2:
    recipient = st.text_input("수신자 (예: 김교수님, 채용담당자)")

st.subheader("2. 핵심 내용")
purpose = st.text_area("메일의 핵심 목적 (결론 중심으로 적어주세요)")
key_data = st.text_input("반드시 포함할 데이터나 수치 (선택 사항)")
context = st.text_area("참고할 이전 메일 내용 (선택 사항)")

st.subheader("3. 스타일 설정")
col3, col4 = st.columns(2)
with col3:
    length = st.radio("메일 길이", ["간결하게 (핵심 위주)", "상세하게 (구체적인 맥락 포함)"])
with col4:
    tone = st.selectbox("어조", ["정중하고 예의 바르게", "결과 중심적이고 명확하게", "자신감 있고 설득력 있게", "친근하고 부드럽게"])

if st.button("메일 초안 작성하기"):
    if recipient and purpose:
        st.info("AI가 조건에 맞춰 메일을 작성하고 있습니다...")
        
        prompt = f"""
        당신은 프로페셔널한 비즈니스 메일 작성 비서입니다. 
        아래의 모든 조건을 엄격하게 반영하여 메일을 작성해주세요.
        
        상황 정보:
        - 발신자 역할: {sender}
        - 수신자: {recipient}
        - 메일 목적: {purpose}
        - 반드시 포함할 데이터/수치: {key_data}
        - 이전 참고 내용: {context}
        
        작성 스타일:
        - 길이: {length}
        - 어조: {tone}
        - 논리 구조: 결론을 가장 먼저 제시하고, 그에 대한 이유(Why)와 요청사항(How)을 구조화하여 작성하세요.
        """
        
        try:
            response = model.generate_content(prompt)
            st.success("메일 작성이 완료되었습니다.")
            st.write(response.text)
        except Exception as e:
            st.error(f"오류가 발생했습니다: {e}")
    else:
        st.warning("수신자와 메일 목적은 반드시 입력해 주세요.")
