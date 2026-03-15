# Shiksha Copilot

Agentic AI platform for vernacular education and bridging learning poverty.

[![Hackathon](https://img.shields.io/badge/Microsoft-AI_Dev_Days_Hackathon_2026-blue.svg)](#)
[![Python](https://img.shields.io/badge/Python-3.8+-yellow.svg)](#)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-red.svg)](#)
[![Azure](https://img.shields.io/badge/Azure_OpenAI-Foundry-0078D4.svg)](#)

## Table of Contents

- [Overview](#overview)
- [Problem Statement](#problem-statement)
- [Solution Approach](#solution-approach)
- [Core Features](#core-features)
- [App Architecture](#app-architecture)
- [Supported Languages](#supported-languages)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Getting Started (Local Development)](#getting-started-local-development)
- [Environment Variables](#environment-variables)
- [Deployment Readiness](#deployment-readiness)
- [Contributing](#contributing)

## Overview

Shiksha Copilot is a B2B enterprise AI platform designed to address the global learning poverty crisis.
Many students struggle with conceptual mastery due to language barriers in STEM education and high student-to-teacher ratios.

This project acts as a digital co-teacher that explains concepts in simple English and then provides a concise summary in the learner's selected language.

## Problem Statement

- Language mismatch reduces conceptual understanding in multilingual classrooms.
- Teachers need scalable support for simplified, culturally relevant explanations.
- Low-resource schools require lightweight, low-infrastructure digital tools.

## Solution Approach

Shiksha Copilot follows an agentic teaching flow:

1. Accepts student questions in English, native scripts, or mixed-language input.
2. Uses Azure OpenAI (`gpt-5.3-chat`) to generate clear concept explanations in simple English.
3. Produces a concise conceptual summary in the selected target language.

## Core Features

- Agentic vernacular adaptation for multilingual STEM understanding.
- Zero-shot handling of multilingual and mixed-language student queries.
- Streamlit-first UX for fast setup and accessibility on low-end devices.
- Azure-ready architecture with serverless economics for scalable adoption.

## App Architecture

### High-Level Diagram

```mermaid
flowchart LR
	U[Student or Teacher] --> S[Streamlit App app.py]
	E[.env and .env.example] --> S
	S --> P[Prompt Orchestration\nSystem Prompt + User Input + Target Language]
	P --> A[Azure OpenAI Deployment\ngpt-5.3-chat]
	A --> R[Concept Explanation + Local Language Summary]
	R --> S
	S --> O[UI Response in Browser]
```

### Component Responsibilities

| Component          | Technology                      | Responsibility                                             |
| ------------------ | ------------------------------- | ---------------------------------------------------------- |
| UI Layer           | Streamlit                       | Collects user query and target language, displays response |
| Prompt Layer       | In-app prompt construction      | Builds teaching-style system prompt for better pedagogy    |
| AI Inference Layer | Azure OpenAI / Azure AI Foundry | Runs model inference using deployed `gpt-5.3-chat`         |
| Config Layer       | `python-dotenv` + `.env`        | Loads secure runtime configuration                         |

### Runtime Flow

1. User enters a technical/scientific question and selects a target language.
2. App builds a structured teaching prompt.
3. Prompt is sent to Azure OpenAI chat completion endpoint.
4. Model response is returned and rendered in Streamlit UI.

## Supported Languages

- Malayalam, Hindi, Tamil, Telugu, Kannada, Bengali, Marathi, Gujarati, Urdu, Punjabi
- Spanish, French, German, Arabic, Mandarin Chinese, Japanese, Korean, Swahili, Russian

## Tech Stack

- Python 3.8+
- Streamlit
- OpenAI Python SDK (AzureOpenAI client)
- python-dotenv
- Microsoft Azure OpenAI / Azure AI Foundry

## Project Structure

```text
.
|- app.py
|- requirements.txt
|- .env.example
|- README.md
```

## Getting Started (Local Development)

### Prerequisites

- Python 3.8 or higher
- Active Microsoft Azure subscription
- Azure OpenAI resource with deployed `gpt-5.3-chat` model

### 1) Clone the Repository

```bash
git clone <your-github-repo-url>
cd Shiksha-Copilot
```

### 2) Create and Activate a Virtual Environment (Recommended)

Windows PowerShell:

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
python -m venv venv
source venv/bin/activate
```

### 3) Install Dependencies

```bash
pip install -r requirements.txt
```

### 4) Configure Environment Variables

Create `.env` in project root (or copy from `.env.example`) and set the values below.

```env
AZURE_OPENAI_ENDPOINT="https://<resource-name>.cognitiveservices.azure.com/"
AZURE_OPENAI_API_KEY="your_azure_openai_api_key_here"
AZURE_OPENAI_DEPLOYMENT_NAME="gpt-5.3-chat"
```

### 5) Run the Application

```bash
streamlit run app.py
```

### 6) Open in Browser

Open `http://localhost:8501`.

## Environment Variables

| Variable                       | Required | Description                       | Example                                                |
| ------------------------------ | -------- | --------------------------------- | ------------------------------------------------------ |
| `AZURE_OPENAI_ENDPOINT`        | Yes      | Azure OpenAI endpoint URL         | `https://<resource-name>.cognitiveservices.azure.com/` |
| `AZURE_OPENAI_API_KEY`         | Yes      | API key for Azure OpenAI resource | `your_azure_openai_api_key_here`                       |
| `AZURE_OPENAI_DEPLOYMENT_NAME` | Yes      | Deployed chat model name          | `gpt-5.3-chat`                                         |

Security note: never commit `.env` to source control.

## Deployment Readiness

Shiksha Copilot is ready for Azure App Service deployment and supports a usage-based, serverless operating model suitable for public education and enterprise pilots.

## Contributing

This project was built for Microsoft AI Dev Days Hackathon 2026.

Contributions are welcome, especially in:

- Improving agentic pedagogy and explanation quality
- Expanding accessibility integrations (for example, Azure Speech-to-Text)
- Enhancing multilingual learning outcomes

Empowering the next generation of innovators with Microsoft AI.
