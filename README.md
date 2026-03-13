# Pizza Voice Agent

A FastAPI-based voice agent integration for checking pizza order status with Vapi AI.

## Features
- Order status checking via API
- Automatic delay detection and compensation code generation
- Vapi AI integration for voice interactions

## Setup
```bash
pip install fastapi uvicorn
uvicorn main:app --reload
```

## API Endpoint
- `POST /check_status` - Check order status (Vapi AI integration)

## Architecture
See [diagram.md](diagram.md) for the sequence diagram.
