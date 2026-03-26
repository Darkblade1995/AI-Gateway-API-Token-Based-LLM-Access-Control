🚀 AI Gateway API — Token-Based LLM Access Control

Author: Luis Fernando Agámez Atehortúa — Software Engineer

🧠 Overview

This project is a production-oriented AI Gateway API built with FastAPI, designed to control and manage access to Large Language Models (LLMs) through a token-based credit system.

It simulates a real-world architecture where:

API consumers authenticate via API Keys
Requests are metered based on token usage
Credits are consumed dynamically per request
Unauthorized or over-limit usage is blocked

This is not just a wrapper — it's a controlled inference gateway, similar in concept to how commercial AI APIs manage billing and access.

⚙️ Architecture
Client → FastAPI Gateway → Auth Layer (Token Control) → LLM (Ollama / Mistral)
Core Components:
FastAPI → High-performance API layer
Custom Auth Middleware → API Key validation + token consumption
Token Estimation Logic → Lightweight cost approximation
Ollama Integration → Local LLM inference using Mistral
Environment Config → Secure API key handling via .env
🔐 Authentication & Credit System
🔑 API Key Validation

Each request must include:

x-api-key: YOUR_API_KEY

If invalid:

401 Unauthorized
💳 Token-Based Credit Consumption

Each user has a limited number of credits:

API_KEY_CREDITS = {
    API_KEY: 5
}
🧮 Token Estimation

A simple heuristic is used:

tokens = len(prompt) // 4
Simulates real token usage
Ensures cost-awareness in requests
Prevents abuse
🚫 Credit Enforcement

If the user exceeds available credits:

403 Forbidden — No tienes suficientes créditos
📉 Real-Time Credit Deduction

Each request dynamically updates usage:

[LOG] User: API_KEY | Tokens usados: X | Créditos restantes: Y
🤖 LLM Integration (Local Inference)

This project uses:

Ollama
Model: mistral
response = ollama.chat(
    model="mistral",
    messages=[
        {"role": "user", "content": prompt}
    ]
)
Why this matters:
Fully local inference (no external API dependency)
Privacy-friendly
Cost-efficient
Production-relevant architecture
📡 API Endpoints
🏠 Health Check
GET /

Response:

{
  "message": "AI Gateway API running"
}
🧠 Generate Response
POST /generate
Parameters:
prompt (string)
x-api-key (header)
Example:
curl -X POST "http://localhost:8000/generate?prompt=Hello" \
     -H "x-api-key: YOUR_API_KEY"
Response:
{
  "response": "Generated text..."
}
🔧 Environment Setup
1. Clone repository
git clone <your-repo>
cd <your-repo>
2. Create .env
API_KEY=your_secure_key
3. Install dependencies
pip install fastapi uvicorn python-dotenv ollama
4. Run server
uvicorn main:app --reload
🧪 Design Philosophy

This project reflects real engineering principles:

✅ Stateless API design
✅ Middleware-based security
✅ Resource metering (token simulation)
✅ Separation of concerns (auth vs LLM)
✅ Local-first AI infrastructure
🚧 Possible Improvements (Production-Ready Evolution)
Redis for distributed credit storage
JWT-based authentication
Real tokenization (tiktoken / sentencepiece)
Rate limiting (per user/IP)
Logging & monitoring (Prometheus + Grafana)
Multi-model routing (GPT, LLaMA, Mistral, etc.)
Billing system integration
💼 About Me

Luis Fernando Agámez Atehortúa
Software Engineer focused on AI systems, backend architecture, and LLM integration

💼 LinkedIn:
https://www.linkedin.com/in/luis-fernando-agamez-44383b267

🌐 Portfolio:
https://darkblade1995.github.io/mi-portafolio/

🧠 Final Note

This project is a simplified but meaningful representation of how real AI platforms manage access, cost, and scalability.

It demonstrates not just coding ability — but system design thinking.