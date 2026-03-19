# ⚾🎤 음성 숫자 야구 AI

음성 입력(STT)과 음성 출력(TTS)을 활용한
**인터랙티브 숫자 야구 게임 AI 프로젝트**입니다.

사용자는 마이크로 숫자를 말하고,
AI는 결과를 계산한 뒤 음성으로 응답합니다.

<img width="578" height="869" alt="image" src="https://github.com/user-attachments/assets/a1fc42bd-bbe1-4aed-96b0-8a9deda182c1" />


---

## 🚀 프로젝트 개요

이 프로젝트는 음성 기반 인터페이스를 활용하여
기존 텍스트 게임을 **AI 음성 인터랙션 게임**으로 확장한 것입니다.

---

## 🔄 동작 흐름

```text
🎤 사용자 음성 입력
   ↓
🧠 STT (SpeechRecognition)
   ↓
🔢 숫자 변환 (한글 → 숫자)
   ↓
⚾ 게임 로직 (스트라이크 / 볼 계산)
   ↓
🤖 LLM (출력 형식 제어)
   ↓
🔊 TTS (gTTS)
   ↓
📱 Streamlit UI 출력
```

---

## 🎯 주요 기능

### 🎤 1. 음성 입력 (STT)

* 마이크를 통해 사용자 입력 수집
* Google Speech API를 활용한 음성 → 텍스트 변환

---

### 🔢 2. 숫자 변환

* "일 이 삼 사" → "1234"
* 숫자 및 한글 입력 모두 처리 가능

---

### ⚾ 3. 숫자 야구 게임 로직

* 랜덤 4자리 숫자 생성 (중복 없음)
* 스트라이크 / 볼 계산

---

### 🤖 4. LLM 기반 응답 생성

* 출력 형식을 강제하여 불필요한 문장 제거
* 항상 일정한 형식 유지

```text
사용자 입력 : 1234
결과 : 1 스트라이크 | 2 볼
시도 횟수 : 3
```

---

### 🔊 5. 음성 출력 (TTS)

* gTTS를 활용한 텍스트 → 음성 변환
* 결과를 음성으로 안내

---

### 📱 6. 채팅 UI (Streamlit)

* 카카오톡 스타일 메시지 UI
* 사용자 / AI 메시지 구분 표시

---

## 🛠️ 사용 기술

* **Python**
* **Streamlit**
* **SpeechRecognition (Google STT)**
* **gTTS (Text-to-Speech)**
* **OpenAI API (LLM)**

---

## ⚙️ 실행 방법

### 1️⃣ 라이브러리 설치

```bash
pip install streamlit SpeechRecognition gtts openai python-dotenv
```

---

### 2️⃣ 실행

```bash
streamlit run chatbot.py
```

---

## 🎮 사용 방법

1. "🎤 숫자 말하기" 버튼 클릭
2. 마이크에 숫자 말하기

   * 예: "일 이 삼 사"
3. 결과 확인

   * 텍스트 + 음성 출력

---

## 💡 프로젝트 특징

* 🎙️ 완전한 **음성 기반 인터페이스**
* 🔁 실시간 인터랙션
* 🤖 LLM을 활용한 출력 형식 제어
* 📱 직관적인 채팅 UI

---

## 🚀 향후 개선

* Whisper 기반 STT 적용 (정확도 향상)
* OpenAI TTS 적용 (자연스러운 음성)
* 감정 기반 AI 응답 추가

---

## 📌 한 줄 소개

> 🎤 말로 하는 숫자 야구 — 음성과 AI를 결합한 인터랙티브 게임
