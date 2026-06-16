import streamlit as st
import speech_recognition as sr

st.title("🎤 AI Agent with Memory")
st.write("Speak your message and the agent will respond.")

# Session memory
if "memory" not in st.session_state:
    st.session_state.memory = {}

if "chat" not in st.session_state:
    st.session_state.chat = []

recognizer = sr.Recognizer()


# Agent logic
def agent(user_input):
    memory = st.session_state.memory

    if "my name is" in user_input.lower():
        name = user_input.lower().replace("my name is", "").strip()
        memory["name"] = name
        return f"Nice to meet you, {name}"

    elif "what is my name" in user_input.lower():
        if "name" in memory:
            return f"Your name is {memory['name']}"
        else:
            return "I do not know your name yet."

    elif "show memory" in user_input.lower():
        return str(memory)

    else:
        return "I can remember your name. Try: My name is Rahul"


# Microphone button
if st.button("🎤 Speak"):
    with sr.Microphone() as source:
        st.info("Listening... Speak now")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

        try:
            user_text = recognizer.recognize_google(audio)
            st.success(f"You said: {user_text}")

            response = agent(user_text)

            st.session_state.chat.append(("You", user_text))
            st.session_state.chat.append(("Agent", response))

        except sr.UnknownValueError:
            st.error("Could not understand audio")

        except sr.RequestError:
            st.error("Internet connection error")


# Display chat history
st.subheader("Conversation")
for sender, msg in st.session_state.chat:
    st.write(f"**{sender}:** {msg}")

# Clear button
if st.button("Clear Chat"):
    st.session_state.chat = []
    st.session_state.memory = {}