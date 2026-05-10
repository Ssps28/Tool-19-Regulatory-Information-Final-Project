# AI Service — Regulatory Filing Automation

## Prerequisites
- Python 3.13+
- Groq API key (free at https://console.groq.com)

## Setup

1. Clone the repo and navigate to the ai-service folder:
    cd ai-service
2. Install dependencies:
    pip install -r requirements.txt
3. Set your Groq API key:
    $env:GROQ_API_KEY="your_key_here"
4. Run the service:
    python app.py
    
Service runs on http://127.0.0.1:5000

## Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| /describe | POST | Returns AI-generated professional description of a filing |
| /recommend | POST | Returns 3 actionable recommendations with priority levels |
| /generate-report | POST | Generates a full structured compliance report |
| /query | POST | RAG-powered Q&A using ChromaDB vector search |
| /analyse-document | POST | Identifies insights and risks from document text |
| /batch-process | POST | Processes up to 20 items at once |

## RAG Pipeline
Documents are chunked (500 chars, 50 overlap), embedded with sentence-transformers,
and stored in ChromaDB. At query time the top 3 most relevant chunks are injected
into the Groq prompt as context.

## Environment Variables
- GROQ_API_KEY — your Groq API key    