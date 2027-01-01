import streamlit as st
from langchain_google_genai import GoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

st.title("Role, Goal and Context Prompt Chatbot")

role = st.selectbox("Select role", options=["AI Engineer", "Data Engineer", "Data Scientist", "Data Analyst"])

goal = st.text_input("Enter your goal")

context = st.text_area("Tell me about your experience")

template = PromptTemplate(template="""
    Your are a senior {AI_role} working in a company. 
    You always have a {AI_goal} goal in a mind and you have the below context: {AI_context}.
""", input_variables=["AI_role", "AI_goal", "AI_context"])

prompt = template.invoke({"AI_role": role, "AI_goal": goal, "AI_context": context})

model = GoogleGenerativeAI(model="gemini-3.5-flash-lite")

response = model.invoke(prompt)

if st.button("Generate"):
    st.write(response)