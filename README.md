# 🎓 Shiksha Copilot

**Agentic AI Platform for Vernacular Education & Bridging Learning Poverty**

[![Hackathon](https://img.shields.io/badge/Microsoft-AI_Dev_Days_Hackathon_2026-blue.svg)](#)
[![Python](https://img.shields.io/badge/Python-3.8+-yellow.svg)](#)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-red.svg)](#)
[![Azure](https://img.shields.io/badge/Azure_OpenAI-Foundry-0078D4.svg)](#)

## 📖 Overview

**Shiksha Copilot** is a B2B Enterprise AI platform designed to eliminate the global "Learning Poverty" crisis. Despite significant educational infrastructure, millions of students fail to achieve conceptual mastery due to the language barrier in STEM education and high student-to-teacher ratios.

This Digital Co-Teacher works alongside human educators to deliver technical instruction in English, instantly followed by a culturally relevant, simplified summary in the student's primary language (Malayalam, Hindi, Tamil, Spanish, etc.) using **Zero-Shot Language Detection**.

## ✨ Key Features

- **Agentic Vernacular Adaptation:** Powered by Azure OpenAI (`gpt-5.3-chat`), the app understands queries in English, native scripts, or mixed languages (e.g., Manglish) and translates complex concepts into simple analogies.
- **Zero-Infrastructure SaaS:** Built with Streamlit for a lightweight, accessible UI that can run on low-end devices in rural schools.
- **Serverless Economics:** Ready for Azure App Services deployment, utilizing consumption-based AI token pricing to ensure affordability for public education systems.

## 🏗️ Architecture

1. **Frontend:** Streamlit
2. **Cloud AI Core:** Microsoft Azure AI Foundry
3. **Model:** `gpt-5.3-chat` (Handles complex reasoning, zero-shot translation, and contextual formatting)
4. **Environment Management:** `python-dotenv` for secure credential handling

---

## 🚀 Getting Started (Local Development)

Follow these instructions to set up and run Shiksha Copilot locally.

### Prerequisites

- Python 3.8 or higher installed on your machine.
- An active **Microsoft Azure** subscription.
- An **Azure OpenAI Service** resource with the `gpt-5.3-chat` model deployed.

### 1. Clone the Repository

```bash
git clone <your-github-repo-url>
cd Shiksha-Copilot
```

2. Install Dependencies
   It is highly recommended to use a virtual environment. Install the required packages using the requirements.txt file:

Bash
pip install -r requirements.txt 3. Configure Environment Variables
Create a .env file in the root directory of the project. Never commit this file to version control. Add your Azure credentials as follows:

Plaintext
AZURE_OPENAI_ENDPOINT="https://<your-resource-name>[.cognitiveservices.azure.com/](https://.cognitiveservices.azure.com/)"
AZURE_OPENAI_API_KEY="your_azure_openai_api_key_here"
AZURE_OPENAI_DEPLOYMENT_NAME="gpt-5.3-chat"
(Note: An example file .env.example is provided in the repository for reference).

4. Run the Application
   Launch the Streamlit app:

Bash
streamlit run app.py
The application will open in your default web browser at http://localhost:8501.

🤝 Contributing
This project was built for the Microsoft AI Dev Days Hackathon. We welcome feedback and suggestions to improve the agentic capabilities and expand accessibility features (such as Azure Speech-to-Text integration).

Empowering the next generation of innovators with Microsoft AI.
