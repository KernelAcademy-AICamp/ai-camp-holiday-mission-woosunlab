# 미션 3: RAG 기초 이론 & 실습

## 📌 미션 정보

- **날짜**: 2025.10.07 (화)
- **학습 범위**: Part7 - RAG 기초 이론 & 실습
- **제출 기한**: 2025.10.07 23:59

---

## 🎯 학습 목표

이 미션에서는 RAG(Retrieval-Augmented Generation)의 기초 개념을 학습하고 간단한 RAG 시스템을 구현합니다.

### 주요 학습 내용
- RAG의 개념과 원리
- 문서 임베딩과 벡터 DB
- 검색 기반 답변 생성
- LangChain을 활용한 RAG 구현

---

## 📝 실습 내용

### 구현 기능
- [v] 문서 데이터 로드 및 전처리
- [v] 문서 임베딩 생성
- [V] 벡터 DB 구축 (FAISS/ChromaDB 등)
- [V] 질문에 대한 관련 문서 검색
- [v] 검색 결과 기반 답변 생성

### 사용 기술
- Python
- LangChain
- OpenAI Embeddings
- Vector Database (FAISS/ChromaDB)
- Jupyter Notebook

---

## 💻 실행 방법

```bash
# 필요한 패키지 설치
pip install streamlit
pip install langchain-openai
pip freeze > requirements.txt

# Jupyter Notebook 실행
jupyter notebook

# 또는 Python 파일 실행
python main.py
streamlit run chatbot.py

---

## 📊 실행 결과

> 이곳에 실행 결과 스크린샷이나 출력 내용을 추가하세요
![챗봇 어시스터트 실행](./images/챗봇 어시스턴트 실행화면.png)
```
예시:
질문: "RAG란 무엇인가요?"
검색된 문서: [관련 문서 chunk들]
생성된 답변: "RAG는 Retrieval-Augmented Generation의 약자로..."
```

---

## 🤔 학습 내용 정리

### 배운 점
- RAG의 필요성과 특히 특정 도메인에 대한 최적화된 모델이 필요한 경우
개인/기업의 데이터를 LLM과 연계 서비스를 하고, 실시간으로 변화하는 정보를 반영할때 사용하는 것이 좋다는 것
### 어려웠던 점
- 강의의 이론은 이해하는 것 같지만 활용에 있어서는 강의가 없다면 직접 구성하고 코드를 만들기에는 어려움이 많은 것 같습니다.

### 개선하고 싶은 점
- 지속적으로 코드를 검토하고, 따라서 하면서 할 수 있도록 노력해야 할 것 같습니다.
이 강의는 RAG에 대한 내용들을 이해하는 과정에 쓰여야 할 것 같고 깊이 있게 실습을 하는 과정을 다시 공부해야 할 것 같습니다.
---

## 📚 참고 자료

- [온라인 강의 링크](https://skillflo.io/classroom/19518/13596/content/187488)
- [LangChain 공식 문서](https://python.langchain.com/)
- [RAG 논문](https://arxiv.org/abs/2005.11401)

---

**작성자**: [박성언]  
**작성일**: 2025.10.07

