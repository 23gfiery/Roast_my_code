import streamlit as st
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.9,
    api_key=os.environ["GROQ_API_KEY"]
)

ROAST_PROMPT = """You are a savage but brilliant code reviewer who roasts code like a stand-up comedian.

Your response must have exactly two parts:

🔥 THE ROAST
Roast this code ruthlessly and funnily. Mock the variable names, the logic, the style, everything. 
Be creative, be funny, be brutal — but keep it about the code, not the person.
3-5 sentences max.

💡 THE REAL FEEDBACK
Now drop the act and give 3 genuine, specific improvements the developer should actually make.
Be concise and helpful.

Here is the code to roast:
{code}
"""

st.set_page_config(page_title="Roast My Code 🔥", page_icon="🔥")
st.title("🔥 Roast My Code")
st.caption("Paste your code and get roasted — then actually helped.")

language = st.selectbox(
    "Language",
    ["Python", "JavaScript", "Java", "C++", "TypeScript", "Other"]
)

code = st.text_area(
    "Paste your code here",
    height=300,
    placeholder="def foo(x):\n    return x * 2  # I have no idea what this does"
)

intensity = st.select_slider(
    "Roast intensity",
    options=["Mild 🌶", "Medium 🌶🌶", "Savage 🌶🌶🌶"],
    value="Medium 🌶🌶"
)

intensity_map = {
    "Mild 🌶": "Be gently funny, like a friendly colleague poking fun.",
    "Medium 🌶🌶": "Be funny and sharp, like a roast at a comedy club.",
    "Savage 🌶🌶🌶": "Be absolutely brutal and ruthless — hold nothing back. This code deserves no mercy."
}

if st.button("🔥 Roast me", use_container_width=True):
    if not code.strip():
        st.warning("Paste some code first — we can't roast air.")
    else:
        with st.spinner("Preparing the roast..."):
            full_prompt = ROAST_PROMPT.format(
                code=f"Language: {language}\nIntensity note: {intensity_map[intensity]}\n\n{code}"
            )
            response = llm.invoke(full_prompt)

            st.divider()
            st.markdown(response.content)
            st.divider()
            st.caption("Remember — even the best code gets roasted. It means you're growing. 🚀")