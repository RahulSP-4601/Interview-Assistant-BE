# Interview Assistant Backend

Backend API for Interview Assistant Desktop Application.

## Tech Stack

- **Framework**: FastAPI (Python)
- **Speech-to-Text**: Deepgram Streaming SDK (WebSockets)
- **AI Engine**: Gemini 1.5 Flash API / OpenAI GPT-4o SDK
- **Database**: Supabase (PostgreSQL + pgvector)
- **Payment**: RazorPay API

## Setup

1. Create virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment:
```bash
cp .env.example .env
# Edit .env with your API keys
```

4. Run development server:
```bash
python app/main.py
# or
uvicorn app.main:app --reload
```

## API Endpoints

- `GET /` - API root
- `GET /health` - Health check

## Project Structure

```
app/
├── main.py           # FastAPI app entry
├── api/              # API routes
├── services/         # Business logic (STT, LLM, etc.)
├── models/           # Database models
└── utils/            # Utility functions
```
