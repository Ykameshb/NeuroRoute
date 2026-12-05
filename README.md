# 🧠 NeuroRoute – Adaptive AI Model Routing System

## 📌 Project Overview

NeuroRoute is an intelligent AI model routing system that analyzes user queries, estimates their complexity, and dynamically selects the most suitable AI provider.

It integrates Groq and Google Gemini to provide adaptive response generation, automatic provider fallback, confidence evaluation, and execution monitoring.

## 🎯 Objectives

- Analyze query complexity.
- Select suitable AI providers dynamically.
- Reduce unnecessary use of advanced models.
- Provide automatic provider fallback.
- Evaluate generated response confidence.
- Monitor execution performance.

## ✨ Key Features

- Query Complexity Detection
- Adaptive AI Provider Selection
- Groq API Integration
- Google Gemini Integration
- Automatic Provider Fallback
- Confidence Evaluation
- Model Escalation
- Execution Time Tracking
- SQLite Execution History
- Interactive Streamlit Dashboard
- Analytics and Provider Comparison

## 🏗️ System Architecture

1. User submits a query.
2. Complexity Estimator analyzes the query.
3. Adaptive Router selects an AI provider.
4. Model Manager communicates with Groq or Gemini.
5. Execution Engine generates the response.
6. Confidence Scorer evaluates the response.
7. Escalation Engine checks whether another provider should be attempted.
8. History Manager stores execution details.
9. Streamlit Dashboard displays results and analytics.

## 🛠️ Technologies Used

- Python
- Streamlit
- Groq API
- Google Gemini API
- SQLite
- Pandas
- Git and GitHub

## 📂 Project Structure

```text
NeuroRoute/
│
├── backend/
│   ├── complexity.py
│   ├── confidence.py
│   ├── escalation.py
│   ├── execution.py
│   ├── history.py
│   ├── model_manager.py
│   └── router.py
│
├── database/
├── frontend/
├── rag/
├── utils/
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
GROQ_API_KEY=your_groq_api_key
GEMINI_API_KEY=your_gemini_api_key