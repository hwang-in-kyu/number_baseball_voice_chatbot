from dotenv import load_dotenv
import random
import speech_recognition as sr
from openai import OpenAI
from gtts import gTTS
import streamlit as st

load_dotenv()
client = OpenAI()

def random_answer() :
    nums = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
    return "".join(random.sample(nums, 4))          # 중복 있으면 안돼 -> .sample 사용

def text_to_num(text) :
    text_num = {"일" : "1", "이" : "2", "삼" : "3", "사" : "4", "오" : "5", "육" : "6", "칠" : "7", "팔" : "8", "구" : "9"}
    
    result = ""

    for word in text.split() :
        if word in text_num :
            result = result + text_num[word]

        elif word.isdigit():
            result = result + word

    return result

def check_score(answer, guess) :
    strike = sum(a == b for a, b in zip(answer, guess))
    ball = sum((g in answer) for g in guess) - strike

    return strike, ball

def speech_to_text() :
    recognizer = sr.Recognizer()

    with sr.Microphone() as source :
        st.info("지금 숫자 4개를 말하세요")
        audio = recognizer.listen(source)

        try: 
            return recognizer.recognize_google(audio, language = "ko-KR")
        
        except :
            return None
        
def ai_response(guess, strike, ball, attempt) :
    prompt = f"""
    숫자 야구 결과를 출력해라.

    규칙:
    - 반드시 아래 형식만 출력
    - 다른 말 절대 금지
    
    출력 형식 :
    사용자 입력 : {guess} \n
    결과 : {strike} 스트라이크 | {ball} 볼 \n
    시도 횟수 : {attempt}
    """

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "너는 출력 형식을 절대 어기지 않는 기계다."},
            {"role": "user", "content": prompt}
        ],
        temperature=0   # 🔥 중요 (랜덤성 제거)
    )

    return response.choices[0].message.content

def tts(text):
    tts = gTTS(text=text, lang='ko')
    file_path = "output.mp3"
    tts.save(file_path)
    return file_path


# UI
st.title("음성 숫자 야구 AI")

if "answer" not in st.session_state:
    st.session_state.answer = random_answer()
    st.session_state.attempts = 0
    st.session_state.chat = []

# 음성 버튼
if st.button("🎤 숫자 말하기"):
    user_text = speech_to_text()

    if user_text:
        st.session_state.chat.append(("user", user_text))

        guess = text_to_num(user_text)

        if len(guess) != 4:
            ai_text = "세 자리 숫자를 말해주세요!"
        else:
            st.session_state.attempts += 1
            strike, ball = check_score(st.session_state.answer, guess)

            if strike == 4:
                ai_text = f"🎉 정답입니다! {st.session_state.attempts}번 만에 맞췄어요!"
                st.session_state.answer = random_answer()
                st.session_state.attempts = 0
            else:
                ai_text = ai_response(guess, strike, ball, st.session_state.attempts)

        # 🔊 TTS
        audio_path = tts(ai_text)

        st.session_state.chat.append(("ai", ai_text))
        st.audio(audio_path)

# 📱 채팅 UI
for role, msg in st.session_state.chat:
    if role == "user":
        st.markdown(f"""
        <div style='
            text-align:right;
            background:#4CAF50;
            color:white;
            padding:10px;
            border-radius:10px;
            margin:5px;
            font-size:18px;
            font-weight:bold;
        '>
        {msg}
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div style='
            text-align:left;
            background:#F1F0F0;
            color:black;
            padding:10px;
            border-radius:10px;
            margin:5px;
            font-size:16px;
        '>
        🤖 {msg}
        </div>
        """, unsafe_allow_html=True)