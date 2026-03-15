# Shiksha Copilot

Agentic AI platform for vernacular education and bridging learning poverty.

[![Hackathon](https://img.shields.io/badge/Microsoft-AI_Dev_Days_Hackathon_2026-blue.svg)](#)
[![Python](https://img.shields.io/badge/Python-3.8+-yellow.svg)](#)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-red.svg)](#)
[![Azure](https://img.shields.io/badge/Azure_OpenAI-Foundry-0078D4.svg)](#)

## Table of Contents

- [Overview](#overview)
- [Problem Statement](#problem-statement)
- [Solution](#solution)
- [Key Features](#key-features)
- [Architecture](#architecture)
- [Supported Languages](#supported-languages)
- [Getting Started (Local Development)](#getting-started-local-development)
- [Deployment Readiness](#deployment-readiness)
- [Contributing](#contributing)

## Overview

Shiksha Copilot is a B2B enterprise AI platform built to address the global learning poverty crisis. Even where educational infrastructure exists, many students still struggle to achieve conceptual mastery because of language barriers in STEM education and high student-to-teacher ratios.

As a digital co-teacher, Shiksha Copilot helps educators deliver technical instruction in English and immediately provide a culturally relevant, simplified summary in a student's primary language using zero-shot language detection.

## Problem Statement

- Students often understand local language explanations better than English-first technical content.
- Large class sizes limit personalized concept reinforcement.
- Teachers need scalable support to simplify difficult STEM topics in multilingual classrooms.

## Solution

Shiksha Copilot provides an agentic learning assistant that:

1. Accepts technical questions in English, native scripts, or mixed language input (for example, Manglish).
2. Explains the concept clearly in English using simple analogies.
3. Produces a concise conceptual summary in the learner's chosen language.

## Key Features

- Agentic Vernacular Adaptation: Powered by Azure OpenAI (`gpt-5.3-chat`) for contextual understanding and multilingual conceptual simplification.
- Zero-Shot Language Detection: Handles multilingual and mixed-language queries without predefined translation pipelines.
- Zero-Infrastructure SaaS UX: Built with Streamlit for lightweight access, including low-end devices in rural school environments.
- Serverless Economics: Ready for Azure App Services deployment with consumption-based AI token pricing for affordability.

## Architecture

| Layer | Technology | Role |
| --- | --- | --- |
| Frontend | Streamlit | Lightweight web interface for students and educators |
| Cloud AI Core | Microsoft Azure AI Foundry / Azure OpenAI | Model hosting and inference |
| Model | `gpt-5.3-chat` | Reasoning, conceptual explanation, and multilingual adaptation |
| Environment Management | `python-dotenv` | Secure local credential loading |

## Supported Languages

The app currently supports conceptual summaries in:

- Malayalam, Hindi, Tamil, Telugu, Kannada, Bengali, Marathi, Gujarati, Urdu, Punjabi
- Spanish, French, German, Arabic, Mandarin Chinese, Japanese, Korean, Swahili, Russian

## Getting Started (Local Development)

Follow the steps below to run Shiksha Copilot locally.

### Prerequisites

- Python 3.8 or higher
- An active Microsoft Azure subscription
- An Azure OpenAI resource with a deployed model (for example, `gpt-5.3-chat`)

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

Create a `.env` file in the project root (or copy from `.env.example`), and add:

```env
AZURE_OPENAI_ENDPOINT="https://<your-resource-name>.cognitiveservices.azure.com/"
AZURE_OPENAI_API_KEY="your_azure_openai_api_key_here"
AZURE_OPENAI_DEPLOYMENT_NAME="gpt-5.3-chat"
```

### 5) Run the Application

```bash
streamlit run app.py
```

### 6) Access the App

Open `http://localhost:8501` in your browser.

## Deployment Readiness

Shiksha Copilot is ready for Azure App Service deployment and aligns with a serverless, usage-based operating model for public education and enterprise pilots.

## Contributing

This project was built for the Microsoft AI Dev Days Hackathon 2026.

Feedback and contributions are welcome, especially for:

- Improving agentic pedagogical behavior
- Expanding accessibility features (for example, Azure Speech-to-Text integration)
- Strengthening multilingual educational outcomes

Empowering the next generation of innovators with Microsoft AI.
