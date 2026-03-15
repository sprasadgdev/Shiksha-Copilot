import streamlit as st
import os
from openai import AzureOpenAI
from dotenv import load_dotenv

# Load keys from .env
load_dotenv()

# Professional UI Setup
st.set_page_config(page_title="Shiksha Copilot", page_icon="🎓")
st.title("🎓 Shiksha Copilot")
st.subheader("Your Agentic Multilingual Co-Teacher")
st.write("Bridging the conceptual gap with AI. Ask any technical or scientific question.")

# Setup Azure OpenAI Client
client = AzureOpenAI(
    api_version="2024-12-01-preview",
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
)

deployment_name = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")

# User Input Section
target_language = st.selectbox(
    "Select Target Language for Summary:", 
    [
        # Indian Languages
        "Malayalam", "Hindi", "Tamil", "Telugu", "Kannada", "Bengali", "Marathi", "Gujarati", "Urdu", "Punjabi",
        # Global Languages
        "Spanish", "French", "German", "Arabic", "Mandarin Chinese", "Japanese", "Korean", "Swahili", "Russian"
    ]
)
user_input = st.text_area("Ask your question (e.g., Explain Quantum Mechanics using a simple analogy):")

if st.button("Ask Shiksha Copilot") and user_input:
    with st.spinner("Analyzing and adapting concept..."):
        try:
            # The core Agentic Prompt we mentioned in the submission
            sys_prompt = f"You are an expert Digital Co-Teacher. Explain the concept clearly in English using simple real-world analogies. Then, provide a precise conceptual summary in {target_language}. Ensure the tone is encouraging."
            
            response = client.chat.completions.create(
                model=deployment_name,
                messages=[
                    {"role": "system", "content": sys_prompt},
                    {"role": "user", "content": user_input}
                ]
            )
            
            st.markdown("### 📚 Conceptual Explanation")
            st.info(response.choices[0].message.content)
            
        except Exception as e:
            st.error(f"Connection Error: {e}. Please check your .env keys and deployment name.")