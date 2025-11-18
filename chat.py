import streamlit as st
import  ollama

def generate_llm_response(prompt, model = 'llama3.2'):
    messages = [
        {
            'role' : 'user',
            'content' : prompt,
        }
    ]

    response = ollama.chat(model=model, messages=messages)
    return response['message']['content']

st.title("LLM Text generator")
st.write("Interact with a Large Language Model (LLM) and generate responses.")

user_prompt = st. text_area("Enter your prompt : ")
if st.button("Generate response"):
    if user_prompt.strip() != "":
        with st.spinner("Gnenerating response..."):
            try:
                response = generate_llm_response(user_prompt)
                st.success("Response generated !")
                st.text_area("LLM Response :", value = response, height=200)
            except Exception as e:
                st.error(f"Error:{str(e)}")
    else :
        st.warning("Please enter a prompt. ")